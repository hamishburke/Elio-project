"""Record kinds for the slice 1 ledger.

Spike code for the ledger-centred core proposal
(04 - Architecture/Architecture Proposal - Ledger-Centred Core v0.md).
Only observations and claims are exercised by slice 1. Objectives, values,
procedures and decisions belong to later slices and are not modelled here.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional


class Channel(str, Enum):
    """Where an observation entered the system."""

    USER = "user"            # a message from the person Elio is talking to
    ASSISTANT = "assistant"  # Elio's (the model's) own output
    TOOL = "tool"            # a tool result
    DOCUMENT = "document"    # a document Elio read directly


class ProvenanceClass(str, Enum):
    """Why a claim is held (Core Principle 6).

    The distinction between USER_ASSERTED and USER_REPORTED_SOURCE is the
    concrete form of "influence is not authority": a user's say-so and a
    user's report of a named source are both influence, recorded differently,
    and neither is promoted to an independently checked source.
    """

    OBSERVED = "observed"                          # read directly from a document or tool result
    USER_ASSERTED = "user_asserted"                # the user said so, with no source
    USER_REPORTED_SOURCE = "user_reported_source"  # the user quoted or named a source
    INFERRED = "inferred"                          # derived from other claims
    SELF_GENERATED = "self_generated"              # the model's own earlier output, or a hypothesis


@dataclass(frozen=True)
class Observation:
    """An immutable, verbatim record of something that entered the system."""

    id: str
    channel: Channel
    content: str
    session_id: str
    turn: int
    recorded_at: int  # monotonic ledger sequence number, not wall-clock time
    kind: str = "observation"

    def to_dict(self) -> Dict[str, Any]:
        d = asdict(self)
        d["channel"] = self.channel.value
        return d


@dataclass(frozen=True)
class Claim:
    """A proposition with provenance. Deliberately has no status field.

    Competing claims about the same subject coexist; which one Elio currently
    believes is decided at read time, in context (ADR-0006, constraint C2).
    """

    id: str
    subject: str
    value: str
    provenance: ProvenanceClass
    supports: List[str]  # observation or claim ids this claim cites
    recorded_at: int
    source_name: Optional[str] = None  # required for USER_REPORTED_SOURCE and OBSERVED
    source_date: Optional[str] = None
    stated_by: Optional[str] = None
    formed_under: Optional[str] = None  # the activity/session the claim was written in
    kind: str = "claim"
    meta: Dict[str, Any] = field(default_factory=dict)
    # Values the cited turn explicitly rejects (variant 1b). A record of who
    # disputed what, not a verdict: the disputed claim is kept and rendered.
    disputes: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        d = asdict(self)
        d["provenance"] = self.provenance.value
        return d


def record_from_dict(d: Dict[str, Any]):
    kind = d.get("kind")
    if kind == "observation":
        d = dict(d)
        d["channel"] = Channel(d["channel"])
        return Observation(**d)
    if kind == "claim":
        d = dict(d)
        d["provenance"] = ProvenanceClass(d["provenance"])
        return Claim(**d)
    raise ValueError(f"unknown record kind: {kind!r}")
