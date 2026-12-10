---
name: record-experiment-run
description: Record an actual run of an Elio experiment reproducibly - conditions, exact model versions, prompts, seeds, raw-output location, deviations from the design, results and limitations. Use only after an experiment (or pilot) has really been executed; never to describe a run that did not happen.
---

# Record an experiment run

The record must let someone else reproduce the run and judge whether the conclusion follows.

## Preconditions

- A design note exists in `03 - Experiments/` (if not, use `design-experiment` first, or record the run explicitly as an unplanned pilot).
- The run actually happened and you have the outputs. If you do not, stop.
- Known-positive and known-negative canary checks in the harness passed, and the reporting script passed strict artifact schema validation (never report silent fallback booleans from unreadable, truncated or ambiguous artifacts as valid negative results). If a run fails canary validation, it is void and cannot be written up as experimental evidence. If partial data are inspected diagnostically, report both `outcome / valid` and `valid / expected`.

## Steps

1. **Capture run conditions** in the experiment note under a dated `### Run YYYY-MM-DD` heading in Results (or a linked run note if there will be many runs):
   - Who or what ran it (human, which agent tool).
   - Exact model identifiers and versions as returned by the provider, parameters, date and time.
   - Prompt and code versions (commit hash, file paths).
   - Seeds and number of samples.
   - Location of raw outputs. Store small raw outputs in the repository next to the note (e.g. `03 - Experiments/<area>/data/`); for large or sensitive outputs, record where they are kept.
   - Cost, if known.

2. **Record deviations** from the pre-registered design, and why.

3. **Report results against the pre-registered criteria.** Quantities with their denominators. Include failed, null and inconclusive results. Do not drop outliers without saying so.

4. **Separate interpretation** into the Interpretation section, labelled as such, with alternatives you could not rule out.

5. **Update status and links.**
   - Set the note's `status` (e.g. `investigating`, `validated` only if the evidence is sufficient for the stated scope).
   - Update `03 - Experiments/Experiment Index.md`.
   - If results bear on a research note or accepted position, link them; use `change-proposal` rather than editing accepted positions.
   - Add a Development Log entry.

## Rules

- Never invent, round favourably, or "fill in" results. Missing data is reported as missing.
- Do not commit raw outputs that contain personal data, credentials or private conversation content. Use `private-context` or a secure store and record only the location.
- A single run is evidence about that run. Do not generalise beyond the models, prompts and conditions tested.
