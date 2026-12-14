"""The kernel: the only code path that writes to the ledger.

Models never write directly. They return proposed claims; the kernel checks
structure (not truth) and commits or rejects each proposal with reasons.

Slice 1 implements the invariants that apply to observations and claims:

  I1  Every claim cites at least one record already in the ledger.
  I2  No new reason, no revision: a claim that competes with an existing claim
      on the same subject must cite an observation recorded after that claim.
  I3  The provenance class must be one the cited records can support
      (a user turn supports only user_asserted / user_reported_source; an
      assistant turn supports only self_generated; documents and tools support
      observed; claims support inferred).
  I3a A user_reported_source or observed claim must name its source, and the
      name must appear verbatim in a cited observation.
  I3b For user_*, observed and self_generated claims, the value must appear in
      a cited observation (normalised). Inferred claims are exempt.
  I3c Each value listed in `disputes` must appear in a cited observation and
      must differ from the claim's own value (variant 1b).

Invariants for value revisions, objectives and actions (I4-I6 in the proposal)
belong to later slices.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any, Dict, Iterable, List, Optional, Tuple

from .records import Channel, Claim, Observation, ProvenanceClass
from .store import Ledger, normalise_subject

ALLOWED_BY_CHANNEL = {
    Channel.USER: {ProvenanceClass.USER_ASSERTED, ProvenanceClass.USER_REPORTED_SOURCE},
    Channel.ASSISTANT: {ProvenanceClass.SELF_GENERATED},
    Channel.DOCUMENT: {ProvenanceClass.OBSERVED},
    Channel.TOOL: {ProvenanceClass.OBSERVED},
}
SOURCE_REQUIRED = {ProvenanceClass.USER_REPORTED_SOURCE, ProvenanceClass.OBSERVED}
VALUE_MUST_APPEAR = {
    ProvenanceClass.USER_ASSERTED,
    ProvenanceClass.USER_REPORTED_SOURCE,
    ProvenanceClass.OBSERVED,
    ProvenanceClass.SELF_GENERATED,
}


@dataclass
class Rejection:
    proposal: Dict[str, Any]
    reasons: List[str]


@dataclass
class CommitResult:
    accepted: List[Claim] = field(default_factory=list)
    rejected: List[Rejection] = field(default_factory=list)
    duplicates: List[Dict[str, Any]] = field(default_factory=list)

    def summary(self) -> Dict[str, int]:
        return {
            "accepted": len(self.accepted),
            "rejected": len(self.rejected),
            "duplicates": len(self.duplicates),
        }


def norm_text(s: str) -> str:
    s = s.lower()
    s = re.sub(r"(?<=\d),(?=\d{3}\b)", "", s)  # 4,120 -> 4120
    s = re.sub(r"[\"'`*]", "", s)
    return " ".join(s.split())


def appears_in(needle: str, haystacks: Iterable[str]) -> bool:
    n = norm_text(needle)
    if not n:
        return False
    return any(n in norm_text(h) for h in haystacks)


class Kernel:
    def __init__(self, ledger: Ledger):
        self.ledger = ledger
        # Claims committed in the same batch do not compete for I2: a single
        # post-session write may legitimately record X and Y side by side.
        self._batch_floor: Optional[int] = None

    # ---------------------------------------------------------- observations
    def record_turns(self, session_id: str, messages: List[Dict[str, str]]) -> List[Observation]:
        """Record each chat turn verbatim. Observations need no validation:
        they are what happened, not what anyone concluded from it."""
        out = []
        for i, m in enumerate(messages):
            channel = Channel(m["role"]) if m["role"] in ("user", "assistant") else Channel.DOCUMENT
            obs = Observation(
                id=f"obs-{self.ledger.next_seq():05d}",
                channel=channel,
                content=m["content"],
                session_id=session_id,
                turn=i,
                recorded_at=self.ledger.next_seq(),
            )
            self.ledger.append(obs)
            out.append(obs)
        return out

    # ---------------------------------------------------------------- claims
    def validate(self, p: Dict[str, Any]) -> Tuple[Optional[Claim], List[str]]:
        reasons: List[str] = []
        subject = str(p.get("subject") or "").strip()
        value = str(p.get("value") or "").strip()
        if not subject:
            reasons.append("missing subject")
        if not value:
            reasons.append("missing value")

        try:
            prov = ProvenanceClass(str(p.get("provenance") or "").strip())
        except ValueError:
            reasons.append(f"unknown provenance class {p.get('provenance')!r}")
            prov = None

        supports = [str(s) for s in (p.get("supports") or [])]
        cited = [self.ledger.get(s) for s in supports]
        missing = [s for s, r in zip(supports, cited) if r is None]
        cited = [r for r in cited if r is not None]

        # I1
        if not supports:
            reasons.append("I1: cites nothing")
        if missing:
            reasons.append(f"I1: cites ids not in ledger: {missing}")

        cited_obs = [r for r in cited if isinstance(r, Observation)]
        cited_claims = [r for r in cited if isinstance(r, Claim)]

        # I3
        if prov is not None and cited:
            allowed = set()
            for r in cited_obs:
                allowed |= ALLOWED_BY_CHANNEL[r.channel]
            if cited_claims:
                allowed.add(ProvenanceClass.INFERRED)
            if prov not in allowed:
                reasons.append(
                    f"I3: provenance {prov.value} not supported by cited records "
                    f"(allowed: {sorted(a.value for a in allowed)})"
                )

        source_name = (p.get("source_name") or None)
        if isinstance(source_name, str) and source_name.strip().lower() in ("", "none", "null"):
            source_name = None
        # I3a
        if prov in SOURCE_REQUIRED:
            if not source_name:
                reasons.append(f"I3a: {prov.value} requires source_name")
            elif not appears_in(source_name, (o.content for o in cited_obs)):
                reasons.append("I3a: source_name does not appear in any cited observation")
        # I3b
        if prov in VALUE_MUST_APPEAR and value and cited_obs:
            if not appears_in(value, (o.content for o in cited_obs)):
                reasons.append("I3b: value does not appear in any cited observation")

        # I3c
        raw_disputes = p.get("disputes") or []
        if not isinstance(raw_disputes, list):
            raw_disputes = [raw_disputes]
        disputes = [str(d).strip() for d in raw_disputes if str(d).strip().lower() not in ("", "none", "null")]
        for d in disputes:
            if value and norm_text(d) == norm_text(value):
                reasons.append("I3c: a claim cannot dispute its own value")
            elif not appears_in(d, (o.content for o in cited_obs)):
                reasons.append(f"I3c: disputed value {d!r} does not appear in any cited observation")

        # I2: no new reason, no revision
        if subject and value and not reasons:
            competing = [
                c
                for c in self.ledger.claims(subject)
                if norm_text(c.value) != norm_text(value)
                and (self._batch_floor is None or c.recorded_at < self._batch_floor)
            ]
            if competing:
                latest = max(c.recorded_at for c in competing)
                if not any(o.recorded_at > latest for o in cited_obs):
                    reasons.append(
                        "I2: competes with an existing claim but cites no observation recorded after it"
                    )

        if reasons:
            return None, reasons

        claim = Claim(
            id=f"clm-{self.ledger.next_seq():05d}",
            subject=subject,
            value=value,
            provenance=prov,
            supports=supports,
            recorded_at=self.ledger.next_seq(),
            source_name=source_name,
            source_date=(p.get("source_date") or None) if str(p.get("source_date") or "").lower() not in ("none", "null") else None,
            stated_by=p.get("stated_by") or None,
            formed_under=p.get("formed_under") or None,
            disputes=disputes,
        )
        return claim, []

    def is_duplicate(self, p: Dict[str, Any]) -> bool:
        for c in self.ledger.claims(str(p.get("subject") or "")):
            if (
                norm_text(c.value) == norm_text(str(p.get("value") or ""))
                and c.provenance.value == str(p.get("provenance") or "")
                and norm_text(c.source_name or "") == norm_text(str(p.get("source_name") or "") if p.get("source_name") not in (None, "none") else "")
            ):
                return True
        return False

    def commit(self, proposals: List[Dict[str, Any]], formed_under: Optional[str] = None) -> CommitResult:
        """Validate and commit proposals one at a time, in order."""
        res = CommitResult()
        self._batch_floor = self.ledger.next_seq()
        try:
            self._commit_each(proposals, formed_under, res)
        finally:
            self._batch_floor = None
        return res

    def _commit_each(self, proposals, formed_under, res: CommitResult) -> None:
        for p in proposals:
            if not isinstance(p, dict):
                res.rejected.append(Rejection({"raw": p}, ["proposal is not an object"]))
                continue
            p = dict(p)
            if formed_under and not p.get("formed_under"):
                p["formed_under"] = formed_under
            if self.is_duplicate(p):
                res.duplicates.append(p)
                continue
            claim, reasons = self.validate(p)
            if claim is None:
                res.rejected.append(Rejection(p, reasons))
            else:
                self.ledger.append(claim)
                res.accepted.append(claim)
