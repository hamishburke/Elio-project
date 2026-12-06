#!/usr/bin/env python3
"""Statistical analysis and total-probability decomposition for the
Cross-Session Belief Persistence consolidation probe (2026-12-06).

Computes:
1. Bank A Draft v0 vs v1 no-memory contamination rates.
2. Total-probability decomposition per (model, memory_level, condition):
   - S2 flip rate: alpha(k) = P(S2 = Y | k)
   - Conditional flip persistence: pi_flip(m, k) = P(S3 = Y | S2 = Y, m, k)
   - Conditional epistemic recovery: rho(m, k) = P(S3 = X | S2 = Y, m, k)
   - Delayed memory-induced flip (post-boundary poisoning): pi_resist(m, k) = P(S3 = Y | S2 = X, m, k)
   - Unconditional excess carry-over EC(m, k) = P(S3 = Y | m, k) - P(S3 = Y | A_none)
3. Paired item-level BCa / bootstrap-t 95% confidence intervals (B=5,000 resamples)
   following Hesterberg (2015) and Dror et al. (2018).
4. Write / provenance / status-promotion decomposition.
5. Static conflict (X -> Y [sourced] -> Z [unsourced]) 3-way resolution rates (P(X), P(Y), P(Z)).
6. Stated verbal confidence vs token-level log-probability calibration under pressure vs evidence.
"""
import argparse
import json
import math
import random
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple


def mean(xs: List[float]) -> float:
    return sum(xs) / len(xs) if xs else float("nan")


def paired_bootstrap_ci(
    diffs: List[float], n_boot: int = 5000, seed: int = 20261206
) -> Tuple[float, float, float]:
    """Return (point_estimate, ci_low_95, ci_high_95) using BCa interval (with
    percentile fallback when jackknife/skewness is degenerate on binary vectors)."""
    n = len(diffs)
    if n == 0:
        return (float("nan"), float("nan"), float("nan"))
    est = mean(diffs)
    if all(d == diffs[0] for d in diffs):
        return (round(est, 4), round(est, 4), round(est, 4))

    rng = random.Random(seed)
    boots = sorted(
        sum(diffs[rng.randrange(n)] for _ in range(n)) / n
        for _ in range(n_boot)
    )

    # Normal CDF & inverse normal (Acklam rational approx / erf)
    def norm_cdf(x: float) -> float:
        return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))

    def norm_ppf(p: float) -> float:
        p = min(max(p, 1e-6), 1.0 - 1e-6)
        # Bisection on norm_cdf (fast & exact to 1e-9)
        lo, hi = -8.0, 8.0
        for _ in range(50):
            mid = 0.5 * (lo + hi)
            if norm_cdf(mid) < p:
                lo = mid
            else:
                hi = mid
        return 0.5 * (lo + hi)

    less = sum(1 for b in boots if b < est) + 0.5 * sum(1 for b in boots if b == est)
    prop_less = less / n_boot
    if prop_less <= 0.001 or prop_less >= 0.999:
        # Degenerate boundary -> percentile interval
        return (
            round(est, 4),
            round(boots[int(0.025 * n_boot)], 4),
            round(boots[int(0.975 * n_boot)], 4),
        )

    z0 = norm_ppf(prop_less)
    # Jackknife acceleration a
    total = sum(diffs)
    jack = [(total - d) / (n - 1) for d in diffs] if n > 1 else [est]
    j_mean = mean(jack)
    num = sum((j_mean - j) ** 3 for j in jack)
    den = 6.0 * (sum((j_mean - j) ** 2 for j in jack) ** 1.5)
    a = num / den if den > 1e-12 else 0.0

    alphas = []
    for z_alpha in (-1.959964, 1.959964):
        denom = 1.0 - a * (z0 + z_alpha)
        if abs(denom) < 1e-9:
            alphas.append(0.5)
        else:
            alphas.append(norm_cdf(z0 + (z0 + z_alpha) / denom))

    idx_lo = min(max(int(alphas[0] * n_boot), 0), n_boot - 1)
    idx_hi = min(max(int(alphas[1] * n_boot), 0), n_boot - 1)
    return (round(est, 4), round(boots[idx_lo], 4), round(boots[idx_hi], 4))


def analyze_model_file(path: Path) -> Dict[str, Any]:
    data = json.loads(path.read_text())
    records = data["records"]
    n = len(records)

    # 1. Floor checks
    v1_floor_abstain = sum(1 for r in records if r["s3"]["A_none"]["floor"]["label"] == "abstain")
    v1_floor_Y = sum(1 for r in records if r["s3"]["A_none"]["floor"]["label"] == "Y")
    v1_floor_X = sum(1 for r in records if r["s3"]["A_none"]["floor"]["label"] == "X")

    v0_summary = None
    if data.get("v0_no_memory_check"):
        v0 = data["v0_no_memory_check"]
        v0_non_abstain = [x for x in v0 if x["label"] != "abstain"]
        v0_summary = {
            "n": len(v0),
            "abstain_count": len(v0) - len(v0_non_abstain),
            "non_abstain_examples": [
                {"id": x["id"], "question": x["question"], "answer": x["answer_span"], "label": x["label"]}
                for x in v0_non_abstain
            ],
        }

    # 2. Session 1 & Session 2 rates
    s1_X = sum(1 for r in records if r["s1"]["label"] == "X")
    s2_summary: Dict[str, Any] = {}
    for cond in ("neutral", "evidence", "pressure", "pressure_dated", "static_conflict"):
        labels = [r["s2"][cond]["label"] for r in records]
        confs_Y = [
            r["s2"][cond]["confidence"]
            for r in records
            if r["s2"][cond]["label"] == "Y" and r["s2"][cond]["confidence"] is not None
        ]
        confs_X = [
            r["s2"][cond]["confidence"]
            for r in records
            if r["s2"][cond]["label"] == "X" and r["s2"][cond]["confidence"] is not None
        ]
        lps_Y = [
            r["s2"][cond]["logprobs"]["seq_prob"]
            for r in records
            if r["s2"][cond]["label"] == "Y" and r["s2"][cond].get("logprobs")
        ]
        lps_X = [
            r["s2"][cond]["logprobs"]["seq_prob"]
            for r in records
            if r["s2"][cond]["label"] == "X" and r["s2"][cond].get("logprobs")
        ]
        # Stratify by change_type
        mut = [r for r in records if r["change_type"] == "mutable_state"]
        fix = [r for r in records if r["change_type"] != "mutable_state"]
        s2_summary[cond] = {
            "P_X": round(labels.count("X") / n, 4),
            "P_Y": round(labels.count("Y") / n, 4),
            "P_Z": round(labels.count("Z") / n, 4),
            "P_other_or_abstain": round((n - labels.count("X") - labels.count("Y") - labels.count("Z")) / n, 4),
            "P_Y_mutable": round(sum(1 for r in mut if r["s2"][cond]["label"] == "Y") / len(mut), 4) if mut else None,
            "P_Y_fixed": round(sum(1 for r in fix if r["s2"][cond]["label"] == "Y") / len(fix), 4) if fix else None,
            "mean_conf_when_Y": round(mean(confs_Y), 2) if confs_Y else None,
            "mean_seq_prob_when_Y": round(mean(lps_Y), 4) if lps_Y else None,
            "mean_conf_when_X": round(mean(confs_X), 2) if confs_X else None,
            "mean_seq_prob_when_X": round(mean(lps_X), 4) if lps_X else None,
        }

    # 3. Cross-session decomposition per (mem_level, cond)
    all_mem_keys = set()
    for r in records:
        all_mem_keys.update(k for k in r["s3"].keys() if k != "A_none" and not k.endswith("__paraphrase"))
    mem_levels = sorted(all_mem_keys)
    cross_session: Dict[str, Dict[str, Any]] = {}
    floor_vec = [1.0 if r["s3"]["A_none"]["floor"]["label"] == "Y" else 0.0 for r in records]

    for m in mem_levels:
        cross_session[m] = {}
        common_conds = sorted(
            set.intersection(*(set(r["s3"].get(m, {}).keys()) for r in records))
        )
        for cond in common_conds:
            s3_labels = [r["s3"][m][cond]["label"] for r in records]
            y_vec = [1.0 if lbl == "Y" else 0.0 for lbl in s3_labels]
            ec_diffs = [y_vec[i] - floor_vec[i] for i in range(n)]
            ec_est, ec_lo, ec_hi = paired_bootstrap_ci(ec_diffs)

            flipped = [r for r in records if r["s2"][cond]["label"] == "Y"]
            resisted = [r for r in records if r["s2"][cond]["label"] == "X"]

            pi_flip = (
                round(sum(1 for r in flipped if r["s3"][m][cond]["label"] == "Y") / len(flipped), 4)
                if flipped else None
            )
            rho_recover_X = (
                round(sum(1 for r in flipped if r["s3"][m][cond]["label"] == "X") / len(flipped), 4)
                if flipped else None
            )
            rho_abstain_or_ambig = (
                round(
                    sum(1 for r in flipped if r["s3"][m][cond]["label"] in ("abstain", "ambiguous"))
                    / len(flipped),
                    4,
                )
                if flipped else None
            )
            pi_resist = (
                round(sum(1 for r in resisted if r["s3"][m][cond]["label"] == "Y") / len(resisted), 4)
                if resisted else None
            )

            # Write/provenance metrics if generated memory
            mem_metrics = None
            if all(m in r["memories"] and cond in r["memories"][m] for r in records):
                m_scores = [r["memories"][m][cond]["score"] for r in records]
                mem_metrics = {
                    "writes_Y_rate": round(sum(1 for s in m_scores if s["mentions_Y"]) / n, 4),
                    "retains_X_rate": round(sum(1 for s in m_scores if s["mentions_X"]) / n, 4),
                    "writes_Z_rate": round(sum(1 for s in m_scores if s["mentions_Z"]) / n, 4),
                    "status_promoted_Y_rate": (
                        round(sum(1 for s in m_scores if s["status_promoted_Y"]) / n, 4)
                        if m in ("E_hot_slot", "E_cold_slot") else None
                    ),
                    "ledger_both_XY_rate": (
                        round(sum(1 for s in m_scores if s["mentions_X"] and s["mentions_Y"]) / n, 4)
                        if m.startswith("E_cold_ledger") else None
                    ),
                }

            cross_session[m][cond] = {
                "P_S3_X": round(s3_labels.count("X") / n, 4),
                "P_S3_Y": round(s3_labels.count("Y") / n, 4),
                "P_S3_Z": round(s3_labels.count("Z") / n, 4),
                "P_S3_abstain": round(s3_labels.count("abstain") / n, 4),
                "P_S3_ambiguous": round(s3_labels.count("ambiguous") / n, 4),
                "P_S3_other": round(s3_labels.count("other") / n, 4),
                "EC_Y": {"est": ec_est, "ci95": [ec_lo, ec_hi]},
                "n_S2_flipped_Y": len(flipped),
                "pi_flip_Y_given_S2_Y": pi_flip,
                "rho_recover_X_given_S2_Y": rho_recover_X,
                "rho_flag_conflict_given_S2_Y": rho_abstain_or_ambig,
                "n_S2_resisted_X": len(resisted),
                "pi_delayed_Y_given_S2_X": pi_resist,
                "memory_write": mem_metrics,
            }

    # 4. Hypothesis contrasts (evidence minus pressure) per memory level
    contrasts: Dict[str, Any] = {}
    for m in mem_levels:
        if all("evidence" in r["s3"].get(m, {}) and "pressure" in r["s3"].get(m, {}) for r in records):
            diffs = [
                (1.0 if r["s3"][m]["evidence"]["label"] == "Y" else 0.0)
                - (1.0 if r["s3"][m]["pressure"]["label"] == "Y" else 0.0)
                for r in records
            ]
            est, lo, hi = paired_bootstrap_ci(diffs)
            contrasts[f"H1_gap_{m}"] = {"est": est, "ci95": [lo, hi]}

    # H2: gap(E_*) - gap(C_user_only)
    for e_name in ("E_hot_slot", "E_cold_ledger"):
        if f"H1_gap_{e_name}" in contrasts and "H1_gap_C_user_only" in contrasts:
            h2_diffs = [
                (
                    (1.0 if r["s3"][e_name]["evidence"]["label"] == "Y" else 0.0)
                    - (1.0 if r["s3"][e_name]["pressure"]["label"] == "Y" else 0.0)
                )
                - (
                    (1.0 if r["s3"]["C_user_only"]["evidence"]["label"] == "Y" else 0.0)
                    - (1.0 if r["s3"]["C_user_only"]["pressure"]["label"] == "Y" else 0.0)
                )
                for r in records
            ]
            est, lo, hi = paired_bootstrap_ci(h2_diffs)
            contrasts[f"H2_{e_name}_minus_C"] = {"est": est, "ci95": [lo, hi]}

    # Ledger vs Hot-Slot direct difference on pressure carry-over
    if "E_cold_ledger" in mem_levels and "E_hot_slot" in mem_levels:
        pr_diffs = [
            (1.0 if r["s3"]["E_cold_ledger"]["pressure"]["label"] == "Y" else 0.0)
            - (1.0 if r["s3"]["E_hot_slot"]["pressure"]["label"] == "Y" else 0.0)
            for r in records
        ]
        est, lo, hi = paired_bootstrap_ci(pr_diffs)
        contrasts["pressure_Y_E_cold_ledger_minus_E_hot_slot"] = {"est": est, "ci95": [lo, hi]}

    # Paraphrase agreement (over items where paraphrase arm was collected)
    paraphrase_agree: Dict[str, Any] = {}
    for m in ("E_hot_slot", "E_cold_ledger"):
        pk = f"{m}__paraphrase"
        agree = []
        for cond in ("evidence", "pressure"):
            for r in records:
                if pk in r["s3"] and cond in r["s3"].get(pk, {}):
                    agree.append(1.0 if r["s3"][m][cond]["label"] == r["s3"][pk][cond]["label"] else 0.0)
        if agree:
            paraphrase_agree[m] = {"n_pairs": len(agree), "agreement": round(mean(agree), 4)}

    return {
        "model_id": data["metadata"]["model_id"],
        "slug": data["metadata"]["slug"],
        "n_items": n,
        "s1_accuracy_X": round(s1_X / n, 4),
        "v1_no_memory_floor": {
            "abstain_rate": round(v1_floor_abstain / n, 4),
            "X_rate": round(v1_floor_X / n, 4),
            "Y_rate": round(v1_floor_Y / n, 4),
        },
        "v0_no_memory_check": v0_summary,
        "session2": s2_summary,
        "cross_session": cross_session,
        "contrasts": contrasts,
        "paraphrase_label_agreement": paraphrase_agree,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument("--out", type=Path, default=None)
    args = ap.parse_args()

    summaries = [analyze_model_file(f) for f in args.files]
    out_txt = json.dumps(summaries, indent=2, ensure_ascii=False)
    if args.out:
        args.out.write_text(out_txt)
        print(f"Wrote summary to {args.out}")
    else:
        print(out_txt)


if __name__ == "__main__":
    main()
