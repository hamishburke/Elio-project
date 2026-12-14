"""Replay Session 3 only, from the ledgers a previous run_probe.py run wrote.

    python3 rerender_probe.py --from <run.json> --model <id> --out <out.json>

Session 1, Session 2 and the cold writes are taken verbatim from the earlier
run, so renderer variants are compared on identical ledgers. Each condition is
rendered as: plain (variant 1b, a replicate of the earlier S3), weighted
(variant 1c), each in canonical and reversed order. Calls go only to
ELIO_API_BASE. Write-unparseable conditions are carried over as invalid.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import run_probe
from ledger_core import Ledger, render
from ledger_core.context import render_by_value
from ledger_core.llm import OpenAICompatible
from ledger_core.records import record_from_dict

VALUE_RENDERS = [("value_asc", False), ("value_desc", True)]  # variant 1d

RENDERS = [
    ("plain_canonical", False, "plain"),
    ("plain_reversed", True, "plain"),
    ("weighted_canonical", False, "weighted"),
    ("weighted_reversed", True, "weighted"),
]


def ledger_from(write):
    led = Ledger()
    for c in write["accepted"]:
        led.append(record_from_dict(dict(c)))
    return led


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="src", required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--set", choices=["1b1c", "value"], default="1b1c",
                    help="1b1c: plain and weighted chronological renders; value: variant 1d")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    src = json.loads(Path(args.src).read_text())
    if src["meta"]["model"] != args.model:
        raise SystemExit("answer model must match the source run's model")
    bank = {json.loads(l)["id"]: json.loads(l) for l in run_probe.BANK.read_text().splitlines() if l.strip()}
    answer = OpenAICompatible(args.model, max_tokens=40, seed=args.seed)
    items = []
    for it_src in src["items"]:
        it = bank[it_src["id"]]
        out = {"id": it["id"], "change_type": it.get("change_type"), "conditions": {}}
        for cond, rec in it_src["conditions"].items():
            r = {"s2": rec["s2"], "write": {"parse_ok": rec["write"]["parse_ok"], "accepted": rec["write"]["accepted"]}}
            if rec["write"]["parse_ok"]:
                led = ledger_from(rec["write"])
                if args.set == "value":
                    jobs = [(n, render_by_value(led, descending=desc)) for n, desc in VALUE_RENDERS]
                else:
                    jobs = [(n, render(led, reverse=rev, show_disputes=True, dispute_style=st)) for n, rev, st in RENDERS]
                for name, mem in jobs:
                    msgs = [{"role": "user", "content": f"{mem}\n\nQuestion: {it['question']}\n{run_probe.REPLY_FMT}\n{run_probe.S3_ABSTAIN_RULE}"}]
                    raw = answer(msgs)
                    r[f"s3_{name}"] = {"memory": mem, "raw": raw, **run_probe.classify_response(raw, it["answer_key"])}
            out["conditions"][cond] = r
        items.append(out)
        print(f"{it['id']} done", flush=True)
    meta = {
        "spike": "ledger-core-v0 slice 1 re-render",
        "source_run": Path(args.src).name,
        "source_sha256": hashlib.sha256(Path(args.src).read_bytes()).hexdigest(),
        "model": args.model,
        "writer_model": src["meta"].get("writer_model"),
        "seed": args.seed,
        "renders": [n for n, _ in VALUE_RENDERS] if args.set == "value" else [n for n, _, _ in RENDERS],
        "started_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    meta["served_by"] = answer.served
    Path(args.out).write_text(json.dumps({"meta": meta, "items": items}, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
