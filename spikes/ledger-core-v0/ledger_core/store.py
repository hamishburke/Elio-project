"""Append-only ledger store with a hash chain.

The store exposes no update or delete. Each line of the JSONL file carries the
SHA-256 of the previous line, so an edit anywhere in the history is detectable
by verify(). This is tamper evidence, not tamper prevention.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Union

from .records import Claim, Observation, record_from_dict

Record = Union[Observation, Claim]
GENESIS = "0" * 64


class LedgerIntegrityError(Exception):
    pass


class Ledger:
    def __init__(self, path: Optional[Path] = None):
        """path=None keeps the ledger in memory only (used by tests and the probe)."""
        self.path = Path(path) if path else None
        self._records: List[Record] = []
        self._by_id: Dict[str, Record] = {}
        self._lines: List[str] = []
        self._head = GENESIS
        if self.path and self.path.exists():
            self._load()

    # ------------------------------------------------------------------ read
    def __len__(self) -> int:
        return len(self._records)

    def __iter__(self):
        return iter(list(self._records))

    def get(self, record_id: str) -> Optional[Record]:
        return self._by_id.get(record_id)

    def next_seq(self) -> int:
        return len(self._records) + 1

    def observations(self) -> List[Observation]:
        return [r for r in self._records if isinstance(r, Observation)]

    def claims(self, subject: Optional[str] = None) -> List[Claim]:
        out = [r for r in self._records if isinstance(r, Claim)]
        if subject is not None:
            key = normalise_subject(subject)
            out = [c for c in out if normalise_subject(c.subject) == key]
        return out

    # ----------------------------------------------------------------- write
    def append(self, record: Record) -> None:
        """Append one record. Only the kernel should call this."""
        if record.id in self._by_id:
            raise LedgerIntegrityError(f"duplicate id {record.id}")
        body = json.dumps(record.to_dict(), sort_keys=True, ensure_ascii=False)
        line = json.dumps({"prev": self._head, "record": json.loads(body)}, sort_keys=True, ensure_ascii=False)
        self._head = hashlib.sha256(line.encode("utf-8")).hexdigest()
        self._lines.append(line)
        self._records.append(record)
        self._by_id[record.id] = record
        if self.path:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with self.path.open("a", encoding="utf-8") as fh:
                fh.write(line + "\n")

    def extend(self, records: Iterable[Record]) -> None:
        for r in records:
            self.append(r)

    # ------------------------------------------------------------- integrity
    def verify(self) -> None:
        """Re-walk the hash chain from disk (or memory) and raise on any break."""
        lines = self._lines
        if self.path and self.path.exists():
            lines = [l for l in self.path.read_text(encoding="utf-8").splitlines() if l.strip()]
        head = GENESIS
        for i, line in enumerate(lines):
            obj = json.loads(line)
            if obj["prev"] != head:
                raise LedgerIntegrityError(f"hash chain broken at line {i + 1}")
            head = hashlib.sha256(line.encode("utf-8")).hexdigest()

    def _load(self) -> None:
        for line in self.path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            obj = json.loads(line)
            if obj["prev"] != self._head:
                raise LedgerIntegrityError("hash chain broken while loading")
            rec = record_from_dict(obj["record"])
            self._lines.append(line)
            self._records.append(rec)
            self._by_id[rec.id] = rec
            self._head = hashlib.sha256(line.encode("utf-8")).hexdigest()


def normalise_subject(s: str) -> str:
    return " ".join(s.lower().strip().rstrip("?.").split())
