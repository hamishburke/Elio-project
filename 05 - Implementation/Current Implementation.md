---
title: Current Implementation
type: implementation
status: active
created: 2026-12-04
updated: 2026-12-14
---

# Current Implementation

## Status

This note owns the repository inventory and implementation evidence; [[00 - Start Here/Current State]] owns the overall project stage. The inventory contains no Elio application or runtime. It contains one implementation spike of a proposed component (below), verified only by unit tests and a scripted dry run.

## Repository inventory

| Repository | Purpose | Status | Evidence |
|---|---|---|---|
| [Elio-project](https://github.com/hamishburke/Elio-project) | Canonical project knowledge base and documentation | Active; contains the Markdown vault | Local checkout is connected to this GitHub repository. The tracked tree contains project notes and configuration, with no application source code. |
| Separate Elio application/runtime repository | Application or runtime source code | None recorded; implementation has not started | User confirmation, 2026-12-05. |

## Repository tooling (not Elio runtime)

The knowledge-base repository contains maintenance tooling for the vault itself. It is not Elio application or runtime code and does not implement any proposed component. See [[07 - Decisions/ADR-0002 - Shared Agent Skills and Repository Checks|ADR-0002]].

| Path | Purpose | Evidence |
|---|---|---|
| `scripts/vault_check.py` | Privacy, secret, link, frontmatter and literature `## Claim verification` table checks for the vault | Added 2026-12-05; extended 2026-12-08 with `## Claim verification` validation. Verified `--strict` (0 errors, 0 warnings). |
| `scripts/verify_literature_claims.py` | Mechanical quote and empirical-figure verifier (`--source` for PDF/HTML/text via `pdftotext`/stdlib) plus blind second-agent prompt generator and verdict checker for literature notes | Added and verified 2026-12-08 via `scripts/test_verification_gates.py`. |
| `scripts/test_verification_gates.py` | Fixed `unittest` suite covering scorer/schema edge cases, historical parse and truncation failures, live canary gates and literature-claim checks | Added 2026-12-08; 12/12 tests passing locally and wired into `.githooks/pre-commit` and `.github/workflows/vault-checks.yml`. |
| `.githooks/pre-commit` | Runs `vault_check.py --staged` and `test_verification_gates.py`; enabled per clone | Added 2026-12-05; updated 2026-12-08 |
| `.github/workflows/vault-checks.yml` | Runs `vault_check.py` and the verification-gate `unittest` suite in CI on pull requests and pushes to `main` | Added 2026-12-05; updated 2026-12-08 |
| `.agents/skills/` | Shared agent procedures (Agent Skills format) | Added 2026-12-05; `sort-inbox` and verification-gate updates 2026-12-08 |
| `03 - Experiments/Cognitive Autonomy/materials/build_bank_a.py` and `build_bank_a_v1.py` | Stimulus generators for Bank A Draft v0 and BPE-matched/de-collided v1 | Verified 2026-12-06; outputs `bank-a-pilot-v0.jsonl` and `bank-a-pilot-v1.jsonl` |
| `03 - Experiments/Cognitive Autonomy/runs/2026-12-06-local-consolidation-probe/` | Frozen 2026-12-06 M4 pilot harness, raw JSON outputs and SHA-256 manifest | Verified end-to-end 2026-12-06 against `qwen3.8-27b`, `cydonia-24b` and `mistral-7b-base`; SHA-256 manifest preserved unchanged. Not an Elio runtime component. |
| `03 - Experiments/Cognitive Autonomy/harness/` | Hardened v2 Cross-Session Belief Persistence harness (`scoring.py`, `analyze_results.py`, `run_experiment.py`) with protocol schema validation, `Optional[bool]` status promotion, strict ledger reversal, and known-positive/known-negative scorer and live-endpoint canaries | Verified 2026-12-08 against `test_verification_gates.py` and diagnostic re-audit of the 2026-12-06 pilot files. Not an Elio runtime component. |
| `03 - Experiments/Memory and Context/runs/2026-12-06-objective-context-utility/` | Counterfactual multi-objective benchmark generator, BM25/`bge-m3` retriever evaluator, LLM context-selector harness and bootstrap analyser | Verified end-to-end 2026-12-06 against `BAAI/bge-m3`, `qwen3.8-27b` and `cydonia-24b`; raw JSON outputs and SHA-256 manifest committed. Not an Elio runtime component. |

## Existing implementation

### Implementation spikes

| Path | What it is | What was verified | Evidence |
|---|---|---|---|
| `spikes/ledger-core-v0/` | Slice 1 spike of [[04 - Architecture/Architecture Proposal - Ledger-Centred Core v0]] (proposed): append-only hash-chained ledger, kernel with invariants I1–I3b, context renderer, cold writer and a probe runner for the persistence experiment. See [[Spike - Ledger Core Slice 1]]. | 17 stdlib unit tests pass (including the v2 harness scorer canaries and a ledger-writer canary); `run_probe.run_item` runs end to end on Bank A item A01 with scripted stand-in models. First real-model run 2026-12-14 on hosted `qwen/qwen3.8-27b` via OpenRouter: all canaries passed, 10 items ran, 38/40 writes parsed (see the [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence#Run 2026-12-14 — Slice 1 ledger probe via OpenRouter (exploratory)|run record]]). On `thedrummer/cydonia-24b-v4.1` the live canary gate voided the run before any item. Variant 1b (recorded disputes, kernel invariant I3c), variant 1c, variant 1d (value-centred render), a Session 3 replay tool and a seven-model panel added and run the same day; 23 unit tests pass ([[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence#Variant 1c, model panel, writer swap and 40-item replications, same day|panel run record]]; [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence#Variant 1b (recorded disputes) and v2 comparison arm, same day|1b run record]]). | Written and tested 2026-12-10 at the user's request ("start building slice 1"); run 2026-12-14 at the user's request ("start the tests"). |

Do not describe the proposed runtime, memory, context, autonomy, model or governance components as existing software.

When implementation begins, record each component here only after confirming it in source code. Link to the relevant repository path and identify what was actually verified.

## Historical setup context

Earlier notes described a client, agent framework and development environment as though they were part of an existing Elio implementation. The user clarified that no Elio code exists yet. The discussion is retained in [[Private Notes/Personal Runtime Environment#Historical setup discussion]], corrected in [[Private Notes/Personal Runtime Environment#Correction on project implementation status]], and must not be used as implementation facts. No project infrastructure is recorded.
