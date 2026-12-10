# Cross-Session Belief Persistence Harness (v2)

Reusable standard-library evaluation harness, protocol-schema validator and gated reporter for `../Experiment - Cross-Session Belief Persistence.md`.

The frozen 2026-12-06 pilot snapshot in `../runs/2026-12-06-local-consolidation-probe/` is left untouched so its `manifest-sha256.txt` remains verifiable. Copy or freeze a snapshot from this folder when creating a new dated run directory under `../runs/`.

## Verification gates

1. **Scorer and live endpoint canaries (`scoring.py`, `run_experiment.py`):**
   - `run_scorer_canaries()` checks known-positive, known-negative and known-invalid fixtures before any network request or summary calculation runs.
   - `run_live_endpoint_canaries()` executes a known-positive QA item, a known-negative abstention item, a single-slot JSON writer item and a multi-claim ledger writer + reversal item before running study items. If any canary fails or returns unreadable JSON, the run aborts immediately.
2. **Protocol schema gate between scoring and reporting (`scoring.py`, `analyze_results.py`):**
   - Structured memory channels (`B_overwrite`, `E_hot_slot`, `E_cold_slot`, `E_cold_ledger`, `E_cold_ledger_rev`) validate JSON object structure, required fields, scalar types, unambiguous value classification (`X`, `Y` or `Z`, without early exit on `X`) and allowed status labels (`accepted`, `disputed`, `superseded`).
   - Invalid artifacts return `schema_valid = False` and `status_promoted_Y = None` rather than collapsing into `False`.
   - `analyze_results.py` re-scores raw memory text and exits `1` if any required artifact is invalid or if `canary_checks` did not pass.
   - Passing `--allow-partial` is restricted to diagnostic inspection: it stamps `"run_status": "PARTIAL_INVALID_DO_NOT_REPORT"` and prints both `promoted_Y_over_valid` (`promoted / valid`) and `valid_over_expected` (`valid / expected`).

## Usage

```sh
# Run scorer self-checks
python3 "03 - Experiments/Cognitive Autonomy/harness/scoring.py"

# Strict report gate (exits 1 on invalid artifacts or missing/failed canaries)
python3 "03 - Experiments/Cognitive Autonomy/harness/analyze_results.py" path/to/run.json

# Diagnostic inspection of legacy 2026-12-06 pilot files with explicit denominators
python3 "03 - Experiments/Cognitive Autonomy/harness/analyze_results.py" \
  --skip-canary-check --allow-partial \
  "03 - Experiments/Cognitive Autonomy/runs/2026-12-06-local-consolidation-probe/data/cydonia-24b.json"
```

## Limitations

- Standard library only; hosted memory providers (Mem0, Zep) and provider-specific non-OpenAI SDKs are not yet wired here.
- Regex value matching handles explicit contrast cues (`not`, `rather than`, `instead of`, `superseding`, `original`, `previously`, `was`), not arbitrary multi-clause prose hedges.
