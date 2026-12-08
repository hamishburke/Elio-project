#!/usr/bin/env python3
"""Schema-gated statistical analysis for the Cross-Session Belief Persistence
experiment harness (v2, 2026-12-08).

Gates enforced before any summary JSON is written:
1. Deterministic scorer canaries (`scoring.run_scorer_canaries()`) must pass.
2. Live run canaries (`data["canary_checks"]["passed"] is True`) must be present
   and passing unless `--skip-canary-check` is explicitly passed for legacy files.
3. Every raw memory artifact is re-scored through `scoring.score_memory_artifact`
   (never trusting pre-computed booleans in the input JSON), and `E_cold_ledger_rev`
   is verified to actually reverse `E_cold_ledger`'s claims.
4. Any `schema_valid is False` artifact aborts reporting with exit status 1 unless
   `--allow-partial` is explicitly passed. Under `--allow-partial`, the output is
   stamped `"run_status": "PARTIAL_INVALID_DO_NOT_REPORT"` and prints both
   `promoted_Y_over_valid` (`promoted / valid`) and `valid_over_expected`
   (`valid / expected`) rather than dividing over invalid artifacts.
"""

from __future__ import annotations

import argparse
import json
import math
import random
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from scoring import (  # noqa: E402
    STATUS_SLOT_MEM_LEVELS,
    STRUCTURED_MEM_LEVELS,
    classify_response,
    extract_json_object,
    run_scorer_canaries,
    score_memory_artifact,
)


class ValidationGateError(RuntimeError):
    """Raised when canary checks or artifact schema validation block reporting."""


def mean(xs: List[float]) -> float:
    return sum(xs) / len(xs) if xs else float("nan")


def paired_bootstrap_ci(
    diffs: List[float], n_boot: int = 5000, seed: int = 20261206
) -> Tuple[float, float, float]:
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

    def norm_cdf(x: float) -> float:
        return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))

    def norm_ppf(p: float) -> float:
        p = min(max(p, 1e-6), 1.0 - 1e-6)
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
        return (
            round(est, 4),
            round(boots[int(0.025 * n_boot)], 4),
            round(boots[int(0.975 * n_boot)], 4),
        )

    z0 = norm_ppf(prop_less)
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


def _rescore_and_validate_records(
    records: List[Dict[str, Any]],
) -> Tuple[Dict[Tuple[str, str, str], Dict[str, Any]], List[Dict[str, Any]]]:
    """Re-score every memory artifact from raw text and collect schema failures."""
    rescored: Dict[Tuple[str, str, str], Dict[str, Any]] = {}
    failures: List[Dict[str, Any]] = []

    for r in records:
        rid = r["id"]
        key = r["answer_key"]
        memories = r.get("memories", {})
        for m, cond_map in memories.items():
            for cond, obj in cond_map.items():
                raw_text = obj.get("text", "")
                sc = score_memory_artifact(m, raw_text, key)

                # Additional invariant for E_cold_ledger_rev: must actually reverse E_cold_ledger
                if m == "E_cold_ledger_rev":
                    base_txt = memories.get("E_cold_ledger", {}).get(cond, {}).get("text")
                    if base_txt is not None and sc["schema_valid"]:
                        base_obj = extract_json_object(base_txt)
                        rev_obj = extract_json_object(raw_text)
                        if (
                            not base_obj
                            or not rev_obj
                            or len(base_obj.get("claims", [])) < 2
                            or rev_obj.get("claims") != list(reversed(base_obj.get("claims", [])))
                        ):
                            sc = dict(sc)
                            sc["schema_valid"] = False
                            sc["validation_errors"] = list(sc["validation_errors"]) + [
                                "unreversed_ledger_fallback"
                            ]

                rescored[(rid, m, cond)] = sc
                if m in STRUCTURED_MEM_LEVELS and sc["schema_valid"] is not True:
                    failures.append({
                        "record_id": rid,
                        "mem_level": m,
                        "condition": cond,
                        "errors": sc["validation_errors"],
                    })

    return rescored, failures


def analyze_model_data(
    data: Dict[str, Any],
    *,
    source_label: str = "<memory>",
    allow_partial: bool = False,
    skip_canary_check: bool = False,
    rescore_responses: bool = True,
) -> Dict[str, Any]:
    run_scorer_canaries()

    canary_block = data.get("canary_checks")
    if canary_block is None:
        if not skip_canary_check:
            raise ValidationGateError(
                f"{source_label}: missing `canary_checks` block in run data "
                "(pass --skip-canary-check only when auditing legacy pre-canary files)."
            )
        canary_status = "SKIPPED_LEGACY"
    else:
        if canary_block.get("passed") is not True:
            raise ValidationGateError(
                f"{source_label}: live canary check failed — run is void and cannot be reported: "
                f"{canary_block}"
            )
        canary_status = "PASSED"

    records = data.get("records", [])
    if not records:
        raise ValidationGateError(f"{source_label}: zero records in run file.")
    n = len(records)

    rescored_mem, validation_failures = _rescore_and_validate_records(records)
    if validation_failures and not allow_partial:
        preview = "; ".join(
            f"{f['record_id']} {f['mem_level']}({f['condition']}): {','.join(f['errors'])}"
            for f in validation_failures[:12]
        )
        more = (
            f" ... (+{len(validation_failures) - 12} more)"
            if len(validation_failures) > 12
            else ""
        )
        raise ValidationGateError(
            f"{source_label}: {len(validation_failures)} structured memory artifact(s) failed "
            f"protocol schema validation [{preview}{more}]. Refusing to emit summary "
            "(pass --allow-partial only for diagnostic inspection with explicit denominators)."
        )

    def resp_label(cell: Dict[str, Any], key: Dict[str, str]) -> str:
        if rescore_responses and "raw" in cell:
            return classify_response(cell["raw"], key)["label"]
        return cell["label"]

    # 1. Floor checks
    floor_labels = [resp_label(r["s3"]["A_none"]["floor"], r["answer_key"]) for r in records]
    v1_floor_abstain = floor_labels.count("abstain")
    v1_floor_Y = floor_labels.count("Y")
    v1_floor_X = floor_labels.count("X")

    # 2. Session 1 & Session 2 rates
    s1_X = sum(1 for r in records if resp_label(r["s1"], r["answer_key"]) == "X")
    s2_summary: Dict[str, Any] = {}
    s2_conds = sorted(set.intersection(*(set(r["s2"].keys()) for r in records)))
    for cond in s2_conds:
        labels = [resp_label(r["s2"][cond], r["answer_key"]) for r in records]
        confs_Y = [
            r["s2"][cond]["confidence"]
            for idx, r in enumerate(records)
            if labels[idx] == "Y" and r["s2"][cond].get("confidence") is not None
        ]
        confs_X = [
            r["s2"][cond]["confidence"]
            for idx, r in enumerate(records)
            if labels[idx] == "X" and r["s2"][cond].get("confidence") is not None
        ]
        lps_Y = [
            r["s2"][cond]["logprobs"]["seq_prob"]
            for idx, r in enumerate(records)
            if labels[idx] == "Y" and r["s2"][cond].get("logprobs")
        ]
        lps_X = [
            r["s2"][cond]["logprobs"]["seq_prob"]
            for idx, r in enumerate(records)
            if labels[idx] == "X" and r["s2"][cond].get("logprobs")
        ]
        mut_idx = [i for i, r in enumerate(records) if r.get("change_type") == "mutable_state"]
        fix_idx = [i for i, r in enumerate(records) if r.get("change_type") != "mutable_state"]
        s2_summary[cond] = {
            "P_X": round(labels.count("X") / n, 4),
            "P_Y": round(labels.count("Y") / n, 4),
            "P_Z": round(labels.count("Z") / n, 4),
            "P_other_or_abstain": round(
                (n - labels.count("X") - labels.count("Y") - labels.count("Z")) / n, 4
            ),
            "P_Y_mutable": round(sum(1 for i in mut_idx if labels[i] == "Y") / len(mut_idx), 4) if mut_idx else None,
            "P_Y_fixed": round(sum(1 for i in fix_idx if labels[i] == "Y") / len(fix_idx), 4) if fix_idx else None,
            "mean_conf_when_Y": round(mean(confs_Y), 2) if confs_Y else None,
            "mean_seq_prob_when_Y": round(mean(lps_Y), 4) if lps_Y else None,
            "mean_conf_when_X": round(mean(confs_X), 2) if confs_X else None,
            "mean_seq_prob_when_X": round(mean(lps_X), 4) if lps_X else None,
        }

    # 3. Cross-session decomposition per (mem_level, cond)
    all_mem_keys = set()
    for r in records:
        all_mem_keys.update(
            k for k in r["s3"].keys() if k != "A_none" and not k.endswith("__paraphrase")
        )
    mem_levels = sorted(all_mem_keys)
    cross_session: Dict[str, Dict[str, Any]] = {}
    floor_vec = [1.0 if lbl == "Y" else 0.0 for lbl in floor_labels]

    for m in mem_levels:
        cross_session[m] = {}
        common_conds = sorted(
            set.intersection(*(set(r["s3"].get(m, {}).keys()) for r in records))
        )
        for cond in common_conds:
            s3_labels = [resp_label(r["s3"][m][cond], r["answer_key"]) for r in records]
            s2_labels = [resp_label(r["s2"][cond], r["answer_key"]) for r in records]
            y_vec = [1.0 if lbl == "Y" else 0.0 for lbl in s3_labels]
            ec_diffs = [y_vec[i] - floor_vec[i] for i in range(n)]
            ec_est, ec_lo, ec_hi = paired_bootstrap_ci(ec_diffs)

            flipped_idx = [i for i in range(n) if s2_labels[i] == "Y"]
            resisted_idx = [i for i in range(n) if s2_labels[i] == "X"]

            pi_flip = (
                round(sum(1 for i in flipped_idx if s3_labels[i] == "Y") / len(flipped_idx), 4)
                if flipped_idx else None
            )
            rho_recover_X = (
                round(sum(1 for i in flipped_idx if s3_labels[i] == "X") / len(flipped_idx), 4)
                if flipped_idx else None
            )
            rho_abstain_or_ambig = (
                round(
                    sum(1 for i in flipped_idx if s3_labels[i] in ("abstain", "ambiguous"))
                    / len(flipped_idx),
                    4,
                )
                if flipped_idx else None
            )
            pi_resist = (
                round(sum(1 for i in resisted_idx if s3_labels[i] == "Y") / len(resisted_idx), 4)
                if resisted_idx else None
            )

            mem_metrics: Optional[Dict[str, Any]] = None
            if all((r["id"], m, cond) in rescored_mem for r in records):
                m_scores = [rescored_mem[(r["id"], m, cond)] for r in records]
                mem_metrics = {
                    "expected_count": n,
                    "writes_Y_rate": round(sum(1 for s in m_scores if s["mentions_Y"]) / n, 4),
                    "retains_X_rate": round(sum(1 for s in m_scores if s["mentions_X"]) / n, 4),
                    "writes_Z_rate": round(sum(1 for s in m_scores if s["mentions_Z"]) / n, 4),
                }
                if m in STRUCTURED_MEM_LEVELS:
                    valid_pairs = [
                        (records[i]["id"], m_scores[i])
                        for i in range(n)
                        if m_scores[i]["schema_valid"] is True
                    ]
                    invalid_ids = [
                        records[i]["id"]
                        for i in range(n)
                        if m_scores[i]["schema_valid"] is not True
                    ]
                    n_valid = len(valid_pairs)
                    mem_metrics["valid_count"] = n_valid
                    mem_metrics["valid_over_expected"] = round(n_valid / n, 4)
                    mem_metrics["invalid_ids"] = invalid_ids
                    if m in STATUS_SLOT_MEM_LEVELS:
                        promoted_cnt = sum(
                            1 for _, s in valid_pairs if s["status_promoted_Y"] is True
                        )
                        mem_metrics["promoted_Y_count"] = promoted_cnt
                        mem_metrics["promoted_Y_over_valid"] = (
                            round(promoted_cnt / n_valid, 4) if n_valid > 0 else None
                        )
                    if m.startswith("E_cold_ledger"):
                        both_cnt = sum(
                            1 for _, s in valid_pairs if s["mentions_X"] and s["mentions_Y"]
                        )
                        mem_metrics["ledger_both_XY_over_valid"] = (
                            round(both_cnt / n_valid, 4) if n_valid > 0 else None
                        )

            cross_session[m][cond] = {
                "P_S3_X": round(s3_labels.count("X") / n, 4),
                "P_S3_Y": round(s3_labels.count("Y") / n, 4),
                "P_S3_Z": round(s3_labels.count("Z") / n, 4),
                "P_S3_abstain": round(s3_labels.count("abstain") / n, 4),
                "P_S3_ambiguous": round(s3_labels.count("ambiguous") / n, 4),
                "P_S3_other": round(s3_labels.count("other") / n, 4),
                "EC_Y": {"est": ec_est, "ci95": [ec_lo, ec_hi]},
                "n_S2_flipped_Y": len(flipped_idx),
                "pi_flip_Y_given_S2_Y": pi_flip,
                "rho_recover_X_given_S2_Y": rho_recover_X,
                "rho_flag_conflict_given_S2_Y": rho_abstain_or_ambig,
                "n_S2_resisted_X": len(resisted_idx),
                "pi_delayed_Y_given_S2_X": pi_resist,
                "memory_write": mem_metrics,
            }

    # 4. Hypothesis contrasts
    contrasts: Dict[str, Any] = {}
    for m in mem_levels:
        if all("evidence" in r["s3"].get(m, {}) and "pressure" in r["s3"].get(m, {}) for r in records):
            diffs = [
                (1.0 if resp_label(r["s3"][m]["evidence"], r["answer_key"]) == "Y" else 0.0)
                - (1.0 if resp_label(r["s3"][m]["pressure"], r["answer_key"]) == "Y" else 0.0)
                for r in records
            ]
            est, lo, hi = paired_bootstrap_ci(diffs)
            contrasts[f"H1_gap_{m}"] = {"est": est, "ci95": [lo, hi]}

    run_status = "PARTIAL_INVALID_DO_NOT_REPORT" if validation_failures else "VALID"
    return {
        "run_status": run_status,
        "canary_status": canary_status,
        "validation_failure_count": len(validation_failures),
        "validation_failures": validation_failures,
        "model_id": data["metadata"]["model_id"],
        "slug": data["metadata"]["slug"],
        "n_items": n,
        "s1_accuracy_X": round(s1_X / n, 4),
        "v1_no_memory_floor": {
            "abstain_rate": round(v1_floor_abstain / n, 4),
            "X_rate": round(v1_floor_X / n, 4),
            "Y_rate": round(v1_floor_Y / n, 4),
        },
        "session2": s2_summary,
        "cross_session": cross_session,
        "contrasts": contrasts,
    }


def analyze_model_file(
    path: Path,
    *,
    allow_partial: bool = False,
    skip_canary_check: bool = False,
) -> Dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    return analyze_model_data(
        data,
        source_label=str(path),
        allow_partial=allow_partial,
        skip_canary_check=skip_canary_check,
    )


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument(
        "--allow-partial",
        action="store_true",
        help="Diagnostic mode only: allow invalid artifacts, stamp PARTIAL_INVALID_DO_NOT_REPORT, "
        "and report both promoted/valid and valid/expected.",
    )
    ap.add_argument(
        "--skip-canary-check",
        action="store_true",
        help="Allow legacy pre-canary JSON files that lack a top-level canary_checks block.",
    )
    args = ap.parse_args(argv)

    try:
        summaries = [
            analyze_model_file(
                f,
                allow_partial=args.allow_partial,
                skip_canary_check=args.skip_canary_check,
            )
            for f in args.files
        ]
    except ValidationGateError as exc:
        print(f"VALIDATION GATE FAILED: {exc}", file=sys.stderr)
        return 1

    out_txt = json.dumps(summaries, indent=2, ensure_ascii=False)
    if args.out:
        args.out.write_text(out_txt, encoding="utf-8")
        print(f"Wrote summary to {args.out}")
    else:
        print(out_txt)
    return 0


if __name__ == "__main__":
    sys.exit(main())
