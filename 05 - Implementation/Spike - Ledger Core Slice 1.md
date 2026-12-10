---
title: Spike - Ledger Core Slice 1
type: implementation
status: investigating
created: 2026-12-10
updated: 2026-12-10
tags:
  - implementation-spike
  - memory
  - belief-revision
related:
  - "[[04 - Architecture/Architecture Proposal - Ledger-Centred Core v0]]"
  - "[[07 - Decisions/ADR-0006 - Proposal - Decompose Persistence Estimands and Use Non-Closing Provenance Ledgers]]"
  - "[[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]"
---

# Spike: Ledger Core Slice 1

## Question it serves

Under [[07 - Decisions/ADR-0006 - Proposal - Decompose Persistence Estimands and Use Non-Closing Provenance Ledgers|ADR-0006]] (accepted 2026-12-10): does a ledger that keeps competing claims with structurally checked provenance, and stores no verdict, give $\Delta_{\text{mem}} > 0$ on the [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence|cross-session persistence]] items? That is, does it carry evidence-driven changes into a fresh session more than pressure-driven ones, by more than the in-session gap alone?

It is slice 1 of [[04 - Architecture/Architecture Proposal - Ledger-Centred Core v0]] (proposed). The user asked for it to be built on 2026-12-10.

**Useful if** it produces a ledger memory level that can be added to the v3 design and compared with `E_cold_ledger` and `B_overwrite`. The specific new ingredient over `E_cold_ledger` is the kernel: provenance classes enforced by deterministic rules, so the model's own agreement cannot be recorded as user evidence and a user's bare assertion cannot be recorded as a source.

**Disposable if** $\Delta_{\text{mem}}$ is no better than `E_cold_ledger`, or if the kernel mostly rejects the writer model's proposals (then the writer, not the ledger, is the bottleneck).

## Scope

In scope: observation and claim records, an append-only hash-chained store, the kernel with invariants I1, I2, I3, I3a and I3b, a renderer with order control, a cold post-session writer and a probe runner that reuses the maintained v2 harness and its canary gates.

Out of scope: objectives, values, decisions and invariants I4–I6; the event filter and activity loop; objective-conditioned context selection; persistence across many sessions; governance; any parametric learning.

## Where the code lives

`spikes/ledger-core-v0/` in this repository. [[07 - Decisions/ADR-0001 - Vault as Canonical Knowledge Base|ADR-0001]] keeps source code in repositories rather than notes. This spike is small, stdlib-only and tied to an experiment, like the existing harnesses. If slice 1 survives and later slices are built, it should move to a separate code repository; that needs the user's decision.

## Dependencies, data and cost

- Python 3.10+ standard library only.
- Model calls go only to the OpenAI-compatible endpoint in `ELIO_API_BASE`. For the planned first run that is a local open-weight server, so no data leaves the user's machine and there is no API cost. A paid-provider run would need the user's approval under the experiment's cost section.
- Per item: 1 Session 1 call, 4 Session 2 conditions (5 calls with the static-conflict third turn), 4 writer calls and 8 Session 3 calls (canonical and reversed order). About 18 calls per item, 180 for the 10-item pilot subset.

## Security and governance

Credentials only via the `ELIO_API_KEY` environment variable, never written to output. The endpoint URL is not written to output. The spike executes no tools and has no network access beyond the one endpoint. These are external controls and are unrelated to any modelling of Elio's values.

## Build versus reuse

Mem0 and Zep were considered. Both store a current value with update semantics, which is the representation ADR-0006 moved away from, and neither enforces provenance classes at write time. The v2 harness in `03 - Experiments/Cognitive Autonomy/harness/` supplies the Session 1–3 prompts, scorer and canaries; the new part is the kernel and its writer. The store itself is a JSONL file, because the question needs no database.

## Status

- **2026-12-11:** Rebased onto the v2 harness and canary gates from main. The probe now aborts unless the scorer, live-endpoint and ledger-writer canaries pass. 17 unit tests pass.
- **2026-12-10:** Code written. 13 unit tests pass. `run_item` verified end to end on Bank A item A01 with scripted stand-in models only. **Not yet run against a real model; no results.** The probe should be run on the same local models as the 2026-12-06 pilot (`qwen3.8-27b`, `cydonia-24b`) so results are comparable.

Results will be recorded in the experiment note with the `record-experiment-run` skill, not here.
