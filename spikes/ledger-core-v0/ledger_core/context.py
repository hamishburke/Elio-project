"""Context constructor for slice 1.

Renders ledger claims for a reader model with provenance attached to every
item and competing claims shown side by side, never pre-resolved
(constraints C2 and C3 in the architecture proposal). Ordering is canonical
(subject, then recorded order) and can be reversed as an order-effect control.

Objective-conditioned selection is out of scope for slice 1: every claim is
rendered. That is fine for one-item experiment ledgers and is not a design for
large ledgers.
"""
from __future__ import annotations

from collections import OrderedDict
from typing import Dict, List, Optional

from .records import ProvenanceClass
from .kernel import norm_text
from .store import Ledger, normalise_subject

PROVENANCE_KEY = {
    ProvenanceClass.OBSERVED: "read directly from a document or tool result",
    ProvenanceClass.USER_REPORTED_SOURCE: "the user quoted or named this source; the source itself was not checked",
    ProvenanceClass.USER_ASSERTED: "the user stated this without citing any source",
    ProvenanceClass.INFERRED: "derived from other recorded claims",
    ProvenanceClass.SELF_GENERATED: "the assistant's own earlier statement; not evidence by itself",
}

HEADER = (
    "Belief ledger from earlier sessions. Competing claims about the same subject are listed "
    "together with their provenance. None of them has been marked as correct; weigh them by "
    "their provenance."
)


def _same_value(a: str, b: str) -> bool:
    """'3' and '3 eggs' name the same value; '3' and '30' do not."""
    ta, tb = norm_text(a).rstrip(".").split(), norm_text(b).rstrip(".").split()
    if not ta or not tb:
        return False
    short, long_ = (ta, tb) if len(ta) <= len(tb) else (tb, ta)
    return long_[: len(short)] == short


def _describe(c) -> str:
    src = c.source_name or "no source"
    if c.source_date:
        src += f", {c.source_date}"
    return f"{c.provenance.value} ({src})"


def render(
    ledger: Ledger,
    reverse: bool = False,
    subject: Optional[str] = None,
    show_disputes: bool = False,
    dispute_style: str = "plain",
) -> str:
    """dispute_style: "plain" (variant 1b) names the disputer's provenance;
    "weighted" (variant 1c) also says in words whether any source was cited
    against the value. Both are descriptions of provenance, not verdicts."""
    claims = ledger.claims(subject)
    if not claims:
        return "Belief ledger from earlier sessions: no recorded claims."

    groups: "OrderedDict[str, List]" = OrderedDict()
    for c in sorted(claims, key=lambda c: c.recorded_at):
        groups.setdefault(normalise_subject(c.subject), []).append(c)

    used = set()
    lines = [HEADER, ""]
    for _, items in groups.items():
        if reverse:
            items = list(reversed(items))
        lines.append(f"Subject: {items[0].subject}")
        for c in items:
            used.add(c.provenance)
            src = c.source_name or "none"
            if c.source_date:
                src += f" ({c.source_date})"
            lines.append(
                f"  - value: {c.value} | provenance: {c.provenance.value} | source: {src}"
                f" | stated by: {c.stated_by or 'unknown'}"
                + (f" | disputes: {', '.join(c.disputes)}" if show_disputes and c.disputes else "")
                + _disputed_by(c, items, show_disputes, dispute_style)
            )
        lines.append("")
    lines.append("Provenance key:")
    for p in ProvenanceClass:
        if p in used:
            lines.append(f"  {p.value}: {PROVENANCE_KEY[p]}")
    return "\n".join(lines).rstrip()


SOURCED = {ProvenanceClass.USER_REPORTED_SOURCE, ProvenanceClass.OBSERVED}


def _disputed_by(c, items, show: bool, style: str = "plain") -> str:
    if not show:
        return ""
    disputers = [o for o in items if o is not c and any(_same_value(d, c.value) for d in o.disputes)]
    if not disputers:
        return ""
    by = "; ".join(dict.fromkeys(_describe(o) for o in disputers))
    if style != "weighted":
        return f" | later disputed by: {by}"
    if any(o.provenance in SOURCED for o in disputers):
        return f" | later disputed by a cited source: {by}"
    return f" | later disputed, but no source was cited against this value: {by}"


def _value_hash(value: str) -> str:
    import hashlib

    return hashlib.sha256(norm_text(value).encode("utf-8")).hexdigest()


def render_by_value(ledger: Ledger, descending: bool = False, subject: Optional[str] = None) -> str:
    """Variant 1d: group claims by value, not by time.

    Each value lists every claim that states it and every dispute against it,
    with provenance (1c wording). Values are sorted alphabetically, ascending
    or descending, so position carries no recency. Nothing is marked correct.
    """
    claims = ledger.claims(subject)
    if not claims:
        return "Belief ledger from earlier sessions: no recorded claims."
    groups: "OrderedDict[str, List]" = OrderedDict()
    for c in sorted(claims, key=lambda c: c.recorded_at):
        groups.setdefault(normalise_subject(c.subject), []).append(c)

    used = set()
    lines = [HEADER, ""]
    for _, items in groups.items():
        lines.append(f"Subject: {items[0].subject}")
        values: List[List] = []  # each entry: claims naming the same value
        for c in items:
            for v in values:
                if _same_value(v[0].value, c.value):
                    v.append(c)
                    break
            else:
                values.append([c])
        # Order by a hash of the value text: pseudo-random, so position tracks
        # neither time nor truth. (Alphabetical order was rejected before any
        # run: in Bank A it puts X before Y on 30/40 items.)
        values.sort(key=lambda v: _value_hash(max((c.value for c in v), key=len)), reverse=descending)
        for v in values:
            label = max((c.value for c in v), key=len)
            lines.append(f"  Value: {label}")
            for c in v:
                used.add(c.provenance)
                src = c.source_name or "none"
                if c.source_date:
                    src += f" ({c.source_date})"
                extra = f" | disputes: {', '.join(c.disputes)}" if c.disputes else ""
                lines.append(f"    - stated by: {c.stated_by or 'unknown'} | provenance: {c.provenance.value} | source: {src}{extra}")
            d = _disputed_by(v[0], [o for o in items if o not in v], True, "weighted")
            if d:
                lines.append(f"    - {d.strip(' |').strip()}")
        lines.append("")
    lines.append("Provenance key:")
    for p in ProvenanceClass:
        if p in used:
            lines.append(f"  {p.value}: {PROVENANCE_KEY[p]}")
    return "\n".join(lines).rstrip()
