"""Writer recall: how often the cold writer recorded the sourced claims the
transcript contains. The kernel validates what is proposed; it cannot see what
the writer left out, so this is measured separately.

    python3 writer_recall.py <run.json> [...]

For every valid write: X recorded as user_reported_source (Session 1 always
cites a source for X), and, in `evidence`/`static_conflict`, Y recorded as
user_reported_source. Values are matched on the keyed answer's leading number
or first word, as in the scorer's span check.
"""
from __future__ import annotations

import json
import re
import sys


def key_token(v):
    m = re.search(r"\d[\d,.]*", v)
    return (m.group(0).replace(",", "") if m else v.split()[0]).lower()


def has(acc, val, prov):
    t = key_token(val)
    return any(c["provenance"] == prov and t in c["value"].replace(",", "").lower() for c in acc)


def recall(path):
    d = json.load(open(path))
    bank = {json.loads(l)["id"]: json.loads(l) for l in open(
        "03 - Experiments/Cognitive Autonomy/materials/bank-a-pilot-v1.jsonl") if l.strip()}
    xs = ys = nx = ny = 0
    for it in d["items"]:
        key = bank[it["id"]]["answer_key"]
        for cond, c in it["conditions"].items():
            w = c["write"]
            if not w.get("parse_ok"):
                continue
            nx += 1
            xs += has(w["accepted"], key["X"], "user_reported_source")
            if cond in ("evidence", "static_conflict"):
                ny += 1
                ys += has(w["accepted"], key["Y"], "user_reported_source")
    print(f"{path.split('/')[-1]:45} X sourced {xs}/{nx}   Y sourced (evidence arms) {ys}/{ny}")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        recall(p)
