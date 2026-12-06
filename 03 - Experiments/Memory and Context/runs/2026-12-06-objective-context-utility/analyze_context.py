#!/usr/bin/env python3
"""Statistical analysis for Experiment: Context Selection Utility (2026-12-06).

Computes accuracy, static-conflict trap rate, stale-initial rate, wrong-objective rate,
oracle recall@k, full-3hop chain hit rate, leave-one-out counterfactual utility drops,
and paired bootstrap 95% CIs across N=16 paired counterfactual episodes.
"""
import argparse
import json
import math
import random
from pathlib import Path
from typing import Any, Dict, List, Tuple


def paired_boot_ci(vals: List[float], n_boot: int = 5000, seed: int = 20261206) -> Tuple[float, float, float]:
    n = len(vals)
    est = sum(vals) / n
    if all(v == vals[0] for v in vals):
        return (round(est, 4), round(est, 4), round(est, 4))
    rng = random.Random(seed)
    boots = sorted(sum(vals[rng.randrange(n)] for _ in range(n)) / n for _ in range(n_boot))
    return (
        round(est, 4),
        round(boots[int(0.025 * n_boot)], 4),
        round(boots[int(0.975 * n_boot)], 4),
    )


def summarize_eval_list(eval_list: List[Dict[str, Any]]) -> Dict[str, Any]:
    n = len(eval_list)
    outcomes = [e["outcome"] for e in eval_list]
    acc_vec = [1.0 if o == "gold" else 0.0 for o in outcomes]
    est, lo, hi = paired_boot_ci(acc_vec)
    out = {
        "accuracy": est,
        "accuracy_ci95": [lo, hi],
        "static_trap_rate": round(outcomes.count("static_trap") / n, 4),
        "stale_initial_rate": round(outcomes.count("stale_initial") / n, 4),
        "wrong_objective_rate": round(outcomes.count("wrong_objective") / n, 4),
        "other_or_abstain_rate": round(outcomes.count("other_or_abstain") / n, 4),
        "mean_context_words": round(sum(e.get("approx_context_words", 0) for e in eval_list) / n, 1),
    }
    if "oracle_recall" in eval_list[0]:
        out["mean_oracle_recall"] = round(sum(e["oracle_recall"] for e in eval_list) / n, 4)
        out["full_3hop_hit_rate"] = round(sum(1 for e in eval_list if e["full_chain_hit"]) / n, 4)
        out["trap_included_rate"] = round(sum(1 for e in eval_list if e["trap_included"]) / n, 4)
    return out


def analyze_file(path: Path) -> Dict[str, Any]:
    data = json.loads(path.read_text())
    eps = data["episodes"]
    n = len(eps)

    fixed_names = list(eps[0]["fixed_evals"].keys())
    fixed_summary = {
        fn: summarize_eval_list([ep["fixed_evals"][fn] for ep in eps])
        for fn in fixed_names
    }

    # Leave-one-out counterfactual marginal utility relative to 3-hop Oracle
    oracle_acc = fixed_summary["S11_oracle_3hop_prov"]["accuracy"]
    loo_utility = {
        "entity_to_subsystem_link": round(oracle_acc - fixed_summary["LOO_drop_entity_link"]["accuracy"], 4),
        "indirect_subsystem_bridge": round(oracle_acc - fixed_summary["LOO_drop_bridge_test"]["accuracy"], 4),
        "dynamic_sourced_rule_update": round(oracle_acc - fixed_summary["LOO_drop_rule_update"]["accuracy"], 4),
    }

    budgeted_summary: Dict[str, Dict[str, Any]] = {}
    for pol in eps[0]["budgeted_evals"].keys():
        budgeted_summary[pol] = {}
        for k_key in eps[0]["budgeted_evals"][pol].keys():
            budgeted_summary[pol][k_key] = summarize_eval_list(
                [ep["budgeted_evals"][pol][k_key] for ep in eps]
            )

    # Key paired hypothesis contrasts
    def diff_ci(vec_a: List[float], vec_b: List[float]) -> Dict[str, Any]:
        d = [vec_a[i] - vec_b[i] for i in range(n)]
        est, lo, hi = paired_boot_ci(d)
        return {"est": est, "ci95": [lo, hi]}

    contrasts = {
        "k5_llmQO_prov_minus_bgeQO_noprov": diff_ci(
            [1.0 if ep["budgeted_evals"]["llm_select_QO_prov"]["k5"]["correct"] else 0.0 for ep in eps],
            [1.0 if ep["budgeted_evals"]["bge_QO_noprov"]["k5"]["correct"] else 0.0 for ep in eps],
        ),
        "k5_llmQO_prov_minus_llmQ_noprov": diff_ci(
            [1.0 if ep["budgeted_evals"]["llm_select_QO_prov"]["k5"]["correct"] else 0.0 for ep in eps],
            [1.0 if ep["budgeted_evals"]["llm_rerank_Q_noprov"]["k5"]["correct"] else 0.0 for ep in eps],
        ),
        "k5_llmQO_prov_minus_llmQO_noprov": diff_ci(
            [1.0 if ep["budgeted_evals"]["llm_select_QO_prov"]["k5"]["correct"] else 0.0 for ep in eps],
            [1.0 if ep["budgeted_evals"]["llm_select_QO_noprov"]["k5"]["correct"] else 0.0 for ep in eps],
        ),
        "k5_llmQO_prov_minus_full24_noprov": diff_ci(
            [1.0 if ep["budgeted_evals"]["llm_select_QO_prov"]["k5"]["correct"] else 0.0 for ep in eps],
            [1.0 if ep["fixed_evals"]["S9_full_24_noprov"]["correct"] else 0.0 for ep in eps],
        ),
        "full24_prov_minus_full24_noprov": diff_ci(
            [1.0 if ep["fixed_evals"]["S10_full_24_prov"]["correct"] else 0.0 for ep in eps],
            [1.0 if ep["fixed_evals"]["S9_full_24_noprov"]["correct"] else 0.0 for ep in eps],
        ),
    }

    return {
        "model_id": data["metadata"]["model_id"],
        "slug": data["metadata"]["slug"],
        "n_episodes": n,
        "fixed_conditions": fixed_summary,
        "leave_one_out_marginal_utility": loo_utility,
        "budgeted_policies": budgeted_summary,
        "paired_contrasts": contrasts,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument("--out", type=Path, default=None)
    args = ap.parse_args()

    res = [analyze_file(f) for f in args.files]
    txt = json.dumps(res, indent=2, ensure_ascii=False)
    if args.out:
        args.out.write_text(txt)
        print(f"Wrote context analysis to {args.out}")
    else:
        print(txt)


if __name__ == "__main__":
    main()
