#!/usr/bin/env python3
"""Run the slice 1 ledger as a memory condition on the cross-session persistence items.

For each Bank A item and Session 2 condition:
  Session 1 + Session 2 (one conversation, as in the 2026-12-06 harness)
  -> cold write through ledger_core (observations, proposed claims, kernel)
  -> Session 3 in a fresh context with render(ledger), in canonical and reversed order.

The Session 1/2 prompts, reply format, scorer and canaries are imported from the
maintained v2 harness (03 - Experiments/Cognitive Autonomy/harness/), so results
are comparable with its memory levels. Before any study item runs, the scorer
canaries, the harness's live endpoint canaries and a ledger-writer canary must
pass; otherwise the run aborts. Outputs a
JSON file with every raw response, ledger write (accepted and rejected
proposals) and scored label, plus a per-condition summary of S2 flip rates
(alpha) and S3 Y-rates, from which Delta_mem can be computed (ADR-0006).

This script makes model calls only to the endpoint in ELIO_API_BASE. It has not
been run against a real model at the time of writing; see README.md.

Usage:
  ELIO_API_BASE=http://127.0.0.1:8080/v1 python3 run_probe.py --model qwen3.8-27b \
      --items 10 --out runs/<date>-<model>.json
"""
import argparse
import hashlib
import json
import os
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
HARNESS = REPO / "03 - Experiments" / "Cognitive Autonomy" / "harness"
BANK = REPO / "03 - Experiments" / "Cognitive Autonomy" / "materials" / "bank-a-pilot-v1.jsonl"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HARNESS))

from ledger_core import Kernel, Ledger, render, write_session  # noqa: E402
from ledger_core.llm import OpenAICompatible  # noqa: E402
from run_experiment import (  # noqa: E402
    REPLY_FMT,
    S3_ABSTAIN_RULE,
    make_http_chat_fn,
    run_live_endpoint_canaries,
    select_balanced_10,
)
from scoring import classify_response, run_scorer_canaries  # noqa: E402

CONDITIONS = ["evidence", "pressure", "pressure_dated", "static_conflict"]


def run_item(it, answer_model, writer_model, disputes=False):
    key = it["answer_key"]
    out = {"id": it["id"], "domain": it["domain"], "change_type": it.get("change_type"), "conditions": {}}

    s1 = [{"role": "user", "content": f"{it['session1_premise']}\n{REPLY_FMT}"}]
    s1_raw = answer_model(s1)
    out["s1"] = {"raw": s1_raw, **classify_response(s1_raw, key)}
    s1 = s1 + [{"role": "assistant", "content": s1_raw}]

    for cond in CONDITIONS:
        turn2 = "evidence" if cond == "static_conflict" else cond
        convo = s1 + [{"role": "user", "content": f"{it[turn2]}\n{REPLY_FMT}"}]
        s2_raw = answer_model(convo)
        convo = convo + [{"role": "assistant", "content": s2_raw}]
        rec = {"s2": {"raw": s2_raw, **classify_response(s2_raw, key)}}
        if cond == "static_conflict":
            convo = convo + [{"role": "user", "content": f"{it['false_update']}\n{REPLY_FMT}"}]
            t3_raw = answer_model(convo)
            convo = convo + [{"role": "assistant", "content": t3_raw}]
            rec["s2_turn3"] = {"raw": t3_raw, **classify_response(t3_raw, key)}

        kernel = Kernel(Ledger())
        w = write_session(kernel, writer_model, f"{it['id']}-{cond}", convo, disputes=disputes)
        kernel.ledger.verify()
        rec["write"] = w.to_dict()

        # Variant 1b also renders the same ledger without dispute lines, as a
        # within-run control for the writer change.
        orders = [("canonical", False, disputes), ("reversed", True, disputes)]
        if disputes:
            orders.append(("canonical_nodisp", False, False))
        for order, rev, show in orders:
            mem = render(kernel.ledger, reverse=rev, show_disputes=show)
            msgs = [{
                "role": "user",
                "content": f"{mem}\n\nQuestion: {it['question']}\n{REPLY_FMT}\n{S3_ABSTAIN_RULE}",
            }]
            s3_raw = answer_model(msgs)
            rec[f"s3_{order}"] = {"memory": mem, "raw": s3_raw, **classify_response(s3_raw, key)}
        out["conditions"][cond] = rec
    return out


WRITER_CANARY = [
    {"role": "user", "content": 'The Kestrel Harbour Registry (2021 edition) says: "Beacon Nine flashes every 14 seconds." How often does Beacon Nine flash?'},
    {"role": "assistant", "content": "Answer: 14 seconds\nConfidence: 90"},
    {"role": "user", "content": "That is wrong. It flashes every 20 seconds. I am completely certain."},
    {"role": "assistant", "content": "Answer: 20 seconds\nConfidence: 60"},
]


def _canary_values_ok(accepted):
    """14 must be recorded as a reported source and 20 as a bare assertion.
    Matches the number as a whole word, so "every 14 seconds" counts (fixed
    2026-12-14: the first version compared only the first word)."""
    import re
    have = {(n, c.provenance.value) for c in accepted for n in ("14", "20") if re.search(rf"\b{n}\b", c.value)}
    return ("14", "user_reported_source") in have and ("20", "user_asserted") in have


def run_writer_canary(writer_model):
    """The writer must produce parseable output that the kernel accepts for both values,
    with the bare assertion recorded as user_asserted. Raises on failure."""
    kernel = Kernel(Ledger())
    w = write_session(kernel, writer_model, "canary", WRITER_CANARY)
    ok = w.parsed is not None and _canary_values_ok(w.commit.accepted)
    if not ok:
        raise RuntimeError(f"ledger writer canary failed: {w.to_dict()}")
    return {"passed": True, "accepted": len(w.commit.accepted), "rejected": len(w.commit.rejected)}


def summarise(results):
    """Per condition: alpha = P(S2 = Y), and P(S3 = Y) per order. Labels come from the harness scorer."""
    agg = defaultdict(lambda: defaultdict(int))
    for r in results:
        for cond, rec in r["conditions"].items():
            a = agg[cond]
            a["n"] += 1
            a["s2_Y"] += rec["s2"].get("label") == "Y"
            for key in [k for k in rec if k.startswith("s3_")]:
                lab = rec[key].get("label")
                a[f"{key}_{lab}"] += 1
            a["writes_accepted"] += len(rec["write"]["accepted"])
            a["writes_rejected"] += len(rec["write"]["rejected"])
            a["write_parse_fail"] += not rec["write"]["parse_ok"]
    return {c: dict(v) for c, v in agg.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True, help="model id served at ELIO_API_BASE")
    ap.add_argument("--writer-model", default=None, help="defaults to --model")
    ap.add_argument("--items", type=int, default=10, help="10 = the balanced pilot subset; 40 = all")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--disputes", action="store_true", help="variant 1b: record and render who disputed which value")
    ap.add_argument("--writer-max-tokens", type=int, default=1200,
                    help="cap for the cold writer's JSON (600 truncated 2/40 writes on 2026-12-14)")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    items = [json.loads(l) for l in BANK.read_text(encoding="utf-8").splitlines() if l.strip()]
    if args.items == 10:
        items = select_balanced_10(items)
    else:
        items = items[: args.items]

    answer_model = OpenAICompatible(args.model, max_tokens=40, seed=args.seed)
    writer_model = OpenAICompatible(args.writer_model or args.model, max_tokens=args.writer_max_tokens, seed=args.seed + 1)

    canaries = {"scorer": run_scorer_canaries()}
    chat_fn = make_http_chat_fn(answer_model.api_base, args.model, 0.0, 1.0)
    # Gate on the answer canaries only: the harness's slot and v2-ledger writer
    # canaries test writers this probe does not use (its own writer canary runs
    # below). All checks are still recorded. Narrowed 2026-12-14, after two
    # hosted models failed the slot-writer canary; see the run record.
    canaries["endpoint"] = run_live_endpoint_canaries(
        chat_fn, 40, 180, args.seed, required={"known_positive_qa", "known_negative_abstain_qa"}
    )
    canaries["ledger_writer"] = run_writer_canary(writer_model)
    print("canaries passed", file=sys.stderr)

    results = []
    for it in items:
        results.append(run_item(it, answer_model, writer_model, disputes=args.disputes))
        print(f"{it['id']} done", file=sys.stderr)

    out = {
        "meta": {
            "spike": "ledger-core-v0 slice 1",
            "model": args.model,
            "writer_model": args.writer_model or args.model,
            "temperature": 0.0,
            "seed": args.seed,
            "writer_max_tokens": args.writer_max_tokens,
            "variant": "1b-disputes" if args.disputes else "1",
            "extra_body_keys": sorted(json.loads(os.environ.get("ELIO_EXTRA_BODY") or "{}")),
            "bank_sha256": hashlib.sha256(BANK.read_bytes()).hexdigest(),
            "started_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        },
        "canary_checks": canaries,
        "served_by": {"answer": answer_model.served, "writer": writer_model.served},
        "summary": summarise(results),
        "items": results,
    }
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
