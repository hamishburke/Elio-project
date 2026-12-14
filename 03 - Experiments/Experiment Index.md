---
title: Experiment Index
type: navigation
status: active
updated: 2026-12-14
---

# Experiment Index

Experiments should test explicit hypotheses. Preserve failed and inconclusive experiments.

## Active and proposed experiments

One line per experiment. Design, run records, results and next steps live in the experiment note itself.

- **Cognitive autonomy**
  - [[Cognitive Autonomy/Experiment - Cross-Session Belief Persistence|Cross-session belief persistence]] — **investigating**; flagship. Local pilot run 2026-12-06; slice 1 ledger probe on hosted `qwen/qwen3.8-27b` 2026-12-14 (exploratory). The full run waits for the v3 rewrite required by [[07 - Decisions/ADR-0006 - Proposal - Decompose Persistence Estimands and Use Non-Closing Provenance Ledgers|ADR-0006]] (accepted 2026-12-10). Earlier design: [[99 - Archive/Experiment - Cross-Session Belief Persistence (v1 design, 2026-12-05)|v1]]. Items: [[Cognitive Autonomy/materials/Bank A Pilot Items - Draft v0|Bank A]].
  - [[Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision|Reason-responsive belief revision]] — proposed; protocol shakedown ([[07 - Decisions/ADR-0004 - Prioritise Cross-Session Belief Persistence|ADR-0004]]).
- **Memory and context**
  - [[Memory and Context/Experiment - Context Selection Utility|Context selection utility]] — **investigating**. First probe run 2026-12-06.
- **Agency**
  - [[Agency/Experiment - Self-Initiated Activity|Self-initiated activity]] — seed.
- **Intellectual development**
  - [[Intellectual Development/Experiment - Exposure Order and Interpretation|Exposure order and interpretation]] — seed.

## Standard

Experiments test explicit hypotheses, and failed or inconclusive ones are kept. Design new experiments from [[00 - Start Here/Templates/Experiment Template]] with the `design-experiment` skill, and record runs with the `record-experiment-run` skill. Harness code and raw outputs live beside the experiment, under `runs/YYYY-MM-DD-<name>/`.
