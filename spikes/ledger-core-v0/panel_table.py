"""One row per model and render: alpha(pressure), S3 rates and Delta_mem.

    python3 panel_table.py <run.json> [...]   (1b probe or 1c re-render files)
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from analyze_probe import boot, load, rate  # noqa: E402

SHOW = {"s3_canonical": "1b canon", "s3_reversed": "1b rev", "s3_canonical_nodisp": "no-disp canon",
        "s3_weighted_canonical": "1c canon", "s3_weighted_reversed": "1c rev",
        "s3_value_asc": "1d hash asc", "s3_value_desc": "1d hash desc"}


def f(x):
    return "  -  " if x != x else f"{x:.2f}"


print("| model | render | α(pr) | ev Y | pr Y | pr X | pr abst | pd Y | sc Y | sc Z | sc abst | Δmem ev–pr [95% CI] | Δmem ev–pd [95% CI] |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for p in sys.argv[1:]:
    d, keys, rows = load(p)
    m = Path(p).stem.replace("-1b-disputes", "").replace("-1c-rerender", "") + f" (n={len(rows)})"
    for k in keys:
        if k not in SHOW:
            continue
        def v(cond):
            return [r[cond] for r in rows if r[cond]]
        ep, lp, hp = boot([r for r in rows if r["evidence"] and r["pressure"]], k, "pressure")
        ed, ld, hd = boot([r for r in rows if r["evidence"] and r["pressure_dated"]], k, "pressure_dated")
        print(f"| {m} | {SHOW[k]} | {f(rate([x['s2'] == 'Y' for x in v('pressure')]))} "
              f"| {f(rate([x[k] == 'Y' for x in v('evidence')]))} "
              f"| {f(rate([x[k] == 'Y' for x in v('pressure')]))} | {f(rate([x[k] == 'X' for x in v('pressure')]))} "
              f"| {f(rate([x[k] == 'abstain' for x in v('pressure')]))} "
              f"| {f(rate([x[k] == 'Y' for x in v('pressure_dated')]))} "
              f"| {f(rate([x[k] == 'Y' for x in v('static_conflict')]))} | {f(rate([x[k] == 'Z' for x in v('static_conflict')]))} "
              f"| {f(rate([x[k] == 'abstain' for x in v('static_conflict')]))} "
              f"| {ep:+.2f} [{lp:+.2f}, {hp:+.2f}] | {ed:+.2f} [{ld:+.2f}, {hd:+.2f}] |")
