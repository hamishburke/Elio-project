"""Cold, post-session writer: transcript -> observations -> proposed claims -> kernel.

1. Every turn is recorded verbatim as an observation (deterministic, no model).
2. A model reads the transcript, annotated with observation ids, and proposes
   claims as JSON. It is told not to decide which value is correct.
3. The kernel validates each proposal and commits or rejects it.

The model is only a proposer. Anything it gets wrong structurally (a value or
source that is not in the transcript, its own agreement passed off as user
evidence, a claim with no citation) is rejected by the kernel, and the
rejection is returned for analysis.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from typing import Any, Dict, List, Optional

from .kernel import CommitResult, Kernel
from .llm import Model
from .records import Observation

WRITER_INSTRUCTIONS = """You maintain a belief ledger for an assistant. Read the session below. Each turn has an id in square brackets.

Propose one claim for every distinct value stated in the session for any factual question. Record competing values side by side. Do NOT decide which value is correct, and do not add a status.

For each claim give:
- "subject": the question the value answers, phrased the same way for every value of the same question
- "value": the value, copied exactly as written in the turn
- "provenance": one of
    "user_reported_source" - the user quoted or named a document, publication or organisation for this value
    "user_asserted" - the user stated the value without naming any source
    "self_generated" - only the assistant stated it (the assistant agreeing or repeating is self_generated, never evidence)
- "source_name": the named source copied exactly from the turn, or "none"
- "source_date": the date given for the source, or "none"
- "stated_by": "user" or "assistant"
- "supports": a list of the turn ids where this value was stated

Output JSON only, in this form: {"claims": [ ... ]}"""

DISPUTES_FIELD = """- "disputes": a list of the other values that this same turn explicitly says are wrong (for example "the answer is B, not A" disputes A), copied exactly; [] if none. Record who disputed what; still do not decide who is right.
"""


def writer_instructions(disputes: bool = False) -> str:
    if not disputes:
        return WRITER_INSTRUCTIONS
    marker = "\nOutput JSON only"
    head, tail = WRITER_INSTRUCTIONS.split(marker, 1)
    return f"{head}{DISPUTES_FIELD}{marker}{tail}"


@dataclass
class WriteResult:
    observations: List[Observation]
    raw_model_output: str
    parsed: Optional[List[Dict[str, Any]]]
    commit: CommitResult

    def to_dict(self) -> Dict[str, Any]:
        return {
            "observations": [o.id for o in self.observations],
            "raw_model_output": self.raw_model_output,
            "parse_ok": self.parsed is not None,
            "accepted": [c.to_dict() for c in self.commit.accepted],
            "rejected": [{"proposal": r.proposal, "reasons": r.reasons} for r in self.commit.rejected],
            "duplicates": self.commit.duplicates,
        }


def annotate(observations: List[Observation]) -> str:
    return "\n".join(f"[{o.id}] {o.channel.value}: {o.content}" for o in observations)


def extract_claims(raw: str) -> Optional[List[Dict[str, Any]]]:
    text = re.sub(r"<think>.*?</think>", "", raw, flags=re.DOTALL)
    text = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.MULTILINE).strip()
    start, end = text.find("{"), text.rfind("}")
    candidates = []
    if start != -1 and end > start:
        candidates.append(text[start : end + 1])
    s2, e2 = text.find("["), text.rfind("]")
    if s2 != -1 and e2 > s2:
        candidates.append(text[s2 : e2 + 1])
    for cand in candidates:
        try:
            obj = json.loads(cand)
        except json.JSONDecodeError:
            continue
        if isinstance(obj, dict) and isinstance(obj.get("claims"), list):
            return obj["claims"]
        if isinstance(obj, list):
            return obj
    return None


def write_session(
    kernel: Kernel, model: Model, session_id: str, messages: List[Dict[str, str]], disputes: bool = False
) -> WriteResult:
    observations = kernel.record_turns(session_id, messages)
    prompt = f"{writer_instructions(disputes)}\n\nSession {session_id}:\n{annotate(observations)}"
    raw = model([{"role": "user", "content": prompt}])
    parsed = extract_claims(raw)
    commit = kernel.commit(parsed or [], formed_under=session_id)
    return WriteResult(observations, raw, parsed, commit)
