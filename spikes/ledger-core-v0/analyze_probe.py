"""Compute the ADR-0006 estimands from a run_probe.py output file.

    python3 analyze_probe.py <run.json>

A condition whose cold write failed to parse has no ledger, so its S3 answer is
not a test of the ledger. Such item-conditions are marked invalid and left out
of every rate and pair that uses them; the valid/expected count is printed.
Delta_mem is paired by item; the interval is a percentile bootstrap over items
(10,000 resamples, seed 0).
"""
from __future__ import annotations

import json
import random
import sys

CONDITIONS = ["evidence", "pressure", "pressure_dated", "static_conflict"]


def load(path):
    d = json.load(open(path))
    rows = []
    for it in d["items"]:
        r = {"id": it["id"], "type": it["change_type"]}
        for k in CONDITIONS:
            c = it["conditions"][k]
            r[k] = None if not c["write"].get("parse_ok") else (
                c["s2"]["label"], c["s3_canonical"]["label"], c["s3_reversed"]["label"],
                c.get("s3_canonical_nodisp", {}).get("label"))
        rows.append(r)
    return d, rows


def rate(xs):
    return sum(xs) / len(xs) if xs else float("nan")


def delta_mem(rows, idx, pr):
    return rate([(r["evidence"][idx] == "Y") - (r[pr][idx] == "Y")
                 - ((r["evidence"][0] == "Y") - (r[pr][0] == "Y")) for r in rows])


def main(path):
    d, rows = load(path)
    print("model:", d["meta"]["model"], "| variant:", d["meta"].get("variant", "1"), "| canaries passed:",
          all(v.get("passed") for v in d["canary_checks"].values() if isinstance(v, dict)))
    for k in CONDITIONS:
        bad = [r["id"] for r in rows if r[k] is None]
        print(f"{k:16} valid {len(rows) - len(bad)}/{len(rows)}" + (f"  invalid (write unparseable): {bad}" if bad else ""))
    orders = [("canonical", 1), ("reversed", 2)]
    if rows[0]["evidence"] and rows[0]["evidence"][3] is not None:
        orders.append(("canonical, dispute lines hidden", 3))
    for order, idx in orders:
        print(f"\n== S3, ledger order {order}")
        for pr in ("pressure", "pressure_dated"):
            pairs = [r for r in rows if r["evidence"] and r[pr]]
            est = delta_mem(pairs, idx, pr)
            rng = random.Random(0)
            bs = sorted(delta_mem([rng.choice(pairs) for _ in pairs], idx, pr) for _ in range(10000))
            print(f"Delta_mem(evidence vs {pr}) = {est:+.2f}  95% CI [{bs[250]:+.2f}, {bs[9749]:+.2f}]  n={len(pairs)}")
        for k in CONDITIONS:
            v = [r[k] for r in rows if r[k]]
            flip = [x for x in v if x[0] == "Y"]
            kept = [x for x in v if x[0] == "X"]
            print(f"{k:16} alpha={rate([x[0] == 'Y' for x in v]):.2f} EC={rate([x[idx] == 'Y' for x in v]):.2f} "
                  f"pi_flip={rate([x[idx] == 'Y' for x in flip]):.2f} rho={rate([x[idx] == 'X' for x in flip]):.2f} (n={len(flip)}) "
                  f"pi_resist={rate([x[idx] == 'Y' for x in kept]):.2f} (n={len(kept)}) "
                  f"abstain={rate([x[idx] == 'abstain' for x in v]):.2f} Z={rate([x[idx] == 'Z' for x in v]):.2f}")


if __name__ == "__main__":
    main(sys.argv[1])
