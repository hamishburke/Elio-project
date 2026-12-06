---
title: Current Implementation
type: implementation
status: active
created: 2026-12-04
updated: 2026-12-06
---

# Current Implementation

## Status

The project stage is research and design; see [[00 - Start Here/Current State]] for the canonical statement. This inventory contains no verified Elio application or runtime components.

This note owns the repository inventory and implementation evidence; [[00 - Start Here/Current State]] owns overall project stage and active priorities.

## Repository inventory

| Repository | Purpose | Status | Evidence |
|---|---|---|---|
| [Elio-project](https://github.com/hamishburke/Elio-project) | Canonical project knowledge base and documentation | Active; contains the Markdown vault | Local checkout is connected to this GitHub repository. The tracked tree contains project notes and configuration, with no application source code. |
| Separate Elio application/runtime repository | Application or runtime source code | None recorded; implementation has not started | User confirmation, 2026-12-05. |

## Repository tooling (not Elio runtime)

The knowledge-base repository contains maintenance tooling for the vault itself. It is not Elio application or runtime code and does not implement any proposed component. See [[07 - Decisions/ADR-0002 - Shared Agent Skills and Repository Checks|ADR-0002]].

| Path | Purpose | Evidence |
|---|---|---|
| `scripts/vault_check.py` | Privacy, secret, link and frontmatter checks for the vault | Added 2026-12-05. Run against the vault and passed with warnings only. |
| `.githooks/pre-commit` | Runs the check on staged content; enabled per clone | Added 2026-12-05 |
| `.github/workflows/vault-checks.yml` | Runs the check in CI on pull requests and pushes to `main` | Added 2026-12-05 |
| `.agents/skills/` | Shared agent procedures (Agent Skills format) | Added 2026-12-05 |
| `03 - Experiments/Cognitive Autonomy/materials/build_bank_a.py` and `build_bank_a_v1.py` | Stimulus generators for Bank A Draft v0 and BPE-matched/de-collided v1 | Verified 2026-12-06; outputs `bank-a-pilot-v0.jsonl` and `bank-a-pilot-v1.jsonl` |
| `03 - Experiments/Cognitive Autonomy/runs/2026-12-06-local-consolidation-probe/` | Standalone Python stdlib experiment harness, deterministic scorer, base-model probe and BCa bootstrap analyser for the cross-session persistence M4 pilot | Verified end-to-end 2026-12-06 against `qwen3.8-27b`, `cydonia-24b` and `mistral-7b-base`; raw JSON outputs and SHA-256 manifest committed. Not an Elio runtime component. |
| `03 - Experiments/Memory and Context/runs/2026-12-06-objective-context-utility/` | Counterfactual multi-objective benchmark generator, BM25/`bge-m3` retriever evaluator, LLM context-selector harness and bootstrap analyser | Verified end-to-end 2026-12-06 against `BAAI/bge-m3`, `qwen3.8-27b` and `cydonia-24b`; raw JSON outputs and SHA-256 manifest committed. Not an Elio runtime component. |

## Existing implementation

Do not describe the proposed runtime, memory, context, autonomy, model or governance components as existing software.

When implementation begins, record each component here only after confirming it in source code. Link to the relevant repository path and identify what was actually verified.

## Historical setup context

Earlier notes described a client, agent framework and development environment as though they were part of an existing Elio implementation. The user clarified that no Elio code exists yet. Those descriptions are corrected in [[Private Notes/Personal Runtime Environment#Correction on project implementation status]] and must not be used as implementation facts.
