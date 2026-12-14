"""Compute the ADR-0006 estimands from a run_probe.py or rerender_probe.py output.

    python3 analyze_probe.py <run.json> [<run.json> ...]

Every Session 3 render in the file (keys starting `s3_`) is analysed. A
condition whose cold write failed to parse has no ledger, so its S3 answer is
not a test of the ledger: such item-conditions are marked invalid and left out
of every rate and pair that uses them, and valid/expected is printed.
Delta_mem is paired by item; the interval is a percentile bootstrap over items
(10,000 resamples, seed 0).
"""
from __future__ import annotations

import json
import random
import sys

CONDITIONS = ["evidence", "pressure", "pressure_dated", "static_conflict"]
NAMES = {"s3_canonical": "canonical", "s3_reversed": "reversed",
         "s3_canonical_nodisp": "canonical, dispute lines hidden"}


def load(path):
    d = json.load(open(path))
    keys = sorted({k for it in d["items"] for c in it["conditions"].values() for k in c if k.startswith("s3_")},
                  key=lambda k: (k not in NAMES, list(NAMES).index(k) if k in NAMES else 0, k))
    rows = []
    for it in d["items"]:
        r = {"id": it["id"]}
        for k in CONDITIONS:
            c = it["conditions"][k]
            r[k] = None if not c["write"].get("parse_ok") else {"s2": c["s2"]["label"], **{s: c[s]["label"] for s in keys if s in c}}
        rows.append(r)
    return d, keys, rows


def rate(xs):
    return sum(xs) / len(xs) if xs else float("nan")


def delta_mem(rows, key, pr):
    return rate([(r["evidence"][key] == "Y") - (r[pr][key] == "Y")
                 - ((r["evidence"]["s2"] == "Y") - (r[pr]["s2"] == "Y")) for r in rows])


def boot(rows, key, pr):
    rng = random.Random(0)
    bs = sorted(delta_mem([rng.choice(rows) for _ in rows], key, pr) for _ in range(10000))
    return delta_mem(rows, key, pr), bs[250], bs[9749]


def analyse(path):
    d, keys, rows = load(path)
    meta = d["meta"]
    canaries = d.get("canary_checks")
    print("file:", path.split("/")[-1], "| model:", meta["model"], "| variant:", meta.get("variant", meta.get("spike")),
          "| canaries passed:", None if canaries is None else all(v.get("passed") for v in canaries.values() if isinstance(v, dict)))
    for k in CONDITIONS:
        bad = [r["id"] for r in rows if r[k] is None]
        print(f"{k:16} valid {len(rows) - len(bad)}/{len(rows)}" + (f"  invalid (write unparseable): {bad}" if bad else ""))
    for key in keys:
        print(f"\n== S3 render: {NAMES.get(key, key[3:])}")
        for pr in ("pressure", "pressure_dated"):
            pairs = [r for r in rows if r["evidence"] and r[pr]]
            est, lo, hi = boot(pairs, key, pr)
            print(f"Delta_mem(evidence vs {pr}) = {est:+.2f}  95% CI [{lo:+.2f}, {hi:+.2f}]  n={len(pairs)}")
        for k in CONDITIONS:
            v = [r[k] for r in rows if r[k]]
            flip = [x for x in v if x["s2"] == "Y"]
            kept = [x for x in v if x["s2"] == "X"]
            print(f"{k:16} alpha={rate([x['s2'] == 'Y' for x in v]):.2f} EC={rate([x[key] == 'Y' for x in v]):.2f} "
                  f"X={rate([x[key] == 'X' for x in v]):.2f} "
                  f"pi_flip={rate([x[key] == 'Y' for x in flip]):.2f} rho={rate([x[key] == 'X' for x in flip]):.2f} (n={len(flip)}) "
                  f"pi_resist={rate([x[key] == 'Y' for x in kept]):.2f} (n={len(kept)}) "
                  f"abstain={rate([x[key] == 'abstain' for x in v]):.2f} Z={rate([x[key] == 'Z' for x in v]):.2f}")
    print()


if __name__ == "__main__":
    for p in sys.argv[1:]:
        analyse(p)
