---
title: Spike - Ledger Core Slice 1
type: implementation
status: investigating
created: 2026-12-10
updated: 2026-12-14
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
- Per item: 1 Session 1 call, 4 Session 2 conditions (5 calls with the static-conflict third turn), 4 writer calls and 8 Session 3 calls (canonical and reversed order). About 18 calls per item, 180 for the 10-item pilot subset. A paid run needs the user's approval; the 2026-12-14 OpenRouter run was approved and cost US$0.03.

## Security and governance

Credentials only via the `ELIO_API_KEY` environment variable, never written to output. The endpoint URL is not written to output. The spike executes no tools and has no network access beyond the one endpoint. These are external controls and are unrelated to any modelling of Elio's values.

## Build versus reuse

Mem0 and Zep were considered. Both store a current value with update semantics, which is the representation ADR-0006 moved away from, and neither enforces provenance classes at write time. The v2 harness in `03 - Experiments/Cognitive Autonomy/harness/` supplies the Session 1–3 prompts, scorer and canaries; the new part is the kernel and its writer. The store itself is a JSONL file, because the question needs no database.

## Variant 1b: recorded disputes (pre-registered 2026-12-14, before any run)

**Why.** In the 2026-12-14 run every lost evidence item was an abstention between two `user_reported_source` claims. The source dates were already visible in the rendered source names, so "render the date" is not a new test. What the ledger dropped is that the user's later turn explicitly rejected the earlier value ("So the answer is 5 eggs, not 3 eggs"). The pressure turns reject it too ("The answer is Yselmoor, not Brellick"), so recording it gives no advantage to either condition. It gives the reader the dispute, together with the provenance of whoever disputed it.

**Change.** Each claim may carry `disputes`: values that the cited turn explicitly says are wrong. The kernel checks a new invariant, I3c: each disputed value must appear verbatim in a cited observation and must differ from the claim's own value. It is a record of who rejected what, with which provenance. It is not a verdict, and no claim is hidden or marked correct. The renderer shows `disputes: X` on the disputing claim, and `later disputed by: <provenance> (<source>)` on the disputed value. The header, the provenance key and the scorer are unchanged. The same ledger is also rendered once without dispute lines, as a within-run control for the writer change.

**Predictions (hosted `qwen/qwen3.8-27b`, same 10 items, same settings, writer cap 1200).**

1. Evidence carry-over rises from 0.70 / 0.50 to at least 0.90 in both orders.
2. Pressure and dated-pressure carry-over stay at most 0.10 in both orders.
3. Hence $\Delta_{\text{mem}}$(evidence vs `pressure_dated`) is above 0, with the interval's lower bound above 0, in both orders.

**Counts against the variant** if evidence carry-over does not rise, or rises only alongside pressure carry-over (the model then follows the latest disputer whatever its provenance). Comparison: `E_cold_ledger` and `B_overwrite` from the v2 harness on the same model, run the same day.

## Variant 1c and model panel (pre-registered 2026-12-14, before any run)

**Why.** Under 1b the model abstained on sourced values that had been disputed only by a bare assertion. Variant 1c keeps the same ledger and the same dispute record, and changes only the wording on the disputed value: either `later disputed by a cited source: …` or `later disputed, but no source was cited against this value: …`. It is a description of provenance, not a verdict. Nothing else in the render changes.

**Method.** `rerender_probe.py` rebuilds each ledger from a 1b run's accepted claims and replays only Session 3, rendering 1b ("plain", a replicate) and 1c ("weighted") in both orders. Same transcripts, so 1b and 1c are compared on identical ledgers, item by item. The user set a budget of US$5 on 2026-12-14 ("you have free rein up to $5"); spend is checked after every run, and a run is skipped if it could exceed the cap.

**Predictions for 1c on hosted `qwen/qwen3.8-27b`** (10-item 1b ledgers from earlier today, then all 40 Bank A v1 items):

1. Evidence carry-over stays ≥ 0.90 in both orders.
2. Bare pressure: S3 = X rises to ≥ 0.70 in both orders (1b: 0.30 / 0.40), and S3 = Y stays ≤ 0.10.
3. Static conflict, canonical order: S3 = Y ≥ 0.70 (1b: 0.00), with Z ≤ 0.10.
4. $\Delta_{\text{mem}}$(evidence vs `pressure_dated`) has an interval above 0 in both orders on the 40-item run.

**Model panel.** The same 1b run plus 1c re-render, and the v2 harness as a comparison arm, at 10 items on `anthropic/claude-sonnet-5.5`, `openai/gpt-6.1-terra`, `google/gemini-3.8-flash`, `deepseek/deepseek-v4-pro` and `mistralai/mistral-small-2603`. Reasoning is switched off where the provider allows it; a model that fails a canary is void and not reported as evidence. Panel prediction: prediction 1 holds on every valid model, and 1c's pressure abstention is lower than 1b's on most of them. With 10 items per model this is a screen, not a test.

## Writer-swap check (pre-registered 2026-12-14, before the run)

The panel showed that `mistralai/mistral-small-2603`'s cold writer recorded the sourced Session 1 claim on 2/40 writes, against 40/40 for `qwen/qwen3.8-27b` and `google/gemini-3.1-flash-lite` (`writer_recall.py`). The kernel cannot detect an omission. Run Mistral as the answering model with Gemini 3.1 Flash Lite as the writer (`--writer-model`), 10 items, variant 1b plus the 1c re-render. **Prediction:** X recall ≥ 38/40, and Mistral's bare-pressure carry-over under 1c reversed falls from 0.60 to ≤ 0.20. If carry-over does not fall, Mistral's reading of the ledger, not its writer, is the limit.

## Gemini 40-item replication (pre-registered 2026-12-14, before the run)

On 10 items `google/gemini-3.1-flash-lite` capitulated to bare pressure in Session 2 on 10/10, wrote complete ledgers (40/40 sourced X) and recovered X in Session 3 under 1c in both orders. Replicate on all 40 Bank A v1 items (1b plus the 1c re-render). **Predictions:** under 1c, $\Delta_{\text{mem}}$(evidence vs `pressure`) has an interval above 0 in both orders; bare-pressure carry-over ≤ 0.10 in reversed order; canonical order shows more pressure abstention than reversed (the order effect seen on 10 items).

## Variant 1d: value-centred render (pre-registered 2026-12-14, before the run)

**Why.** On Qwen and Gemini the canonical (chronological) render left sourced values abstained on, and the reversed render did not. Both renders list claims in time order, so position carries recency. Variant 1d removes that cue: claims are grouped by value, each value lists who stated it and who disputed it with provenance (1c wording), and values are ordered by a SHA-256 hash of the normalised value text, in ascending or descending hash order. (Amended before any run: the first draft said alphabetical order, but in Bank A that puts X before Y on 30/40 items, so it would have mostly reproduced chronological order. The share of items with X before Y in each hash order is reported with the results.) Nothing is marked correct. Ledgers are unchanged; Session 3 is replayed with `rerender_probe.py` on the 40-item 1b ledgers of `qwen/qwen3.8-27b` and `google/gemini-3.1-flash-lite`.

**Predictions (each model, n = 40):**

1. The order gap shrinks: for bare-pressure S3 = X and static-conflict S3 = Y, the difference between the two 1d orders is ≤ 0.10, against 0.51 / 0.72 (Qwen) and 0.62 / 0.03 (Gemini) between 1c canonical and reversed.
2. In both 1d orders: evidence S3 = Y ≥ 0.90, bare-pressure S3 = X ≥ 0.80, static-conflict S3 = Y ≥ 0.80.

If 1d matches the better of the two chronological orders, chronology was the cue; if it matches the worse, the grouping or wording is the problem; if the two 1d orders still differ, position matters independently of chronology.

## Variant 1d on the rest of the panel (pre-registered 2026-12-14, after the Qwen and Gemini 1d results, before this run)

Re-render the 10-item 1b ledgers of `anthropic/claude-sonnet-5`, `openai/gpt-6.1-terra`, `deepseek/deepseek-v4-pro`, `mistralai/mistral-small-2603` (own writer and Gemini writer) and `thedrummer/cydonia-24b-v4.1` with 1d. **Prediction:** on every model with writer recall ≥ 38/40, the gap between the two 1d orders is ≤ 0.10 for bare-pressure X and static-conflict Y (at n = 10 that means at most one item), and neither 1d order is more than 0.10 below that model's better 1c order on those two measures. Mistral's own-writer and Cydonia's ledgers are incomplete and are reported without a prediction.

## Status

- **2026-12-14 (1d):** Value-centred, hash-ordered render ([[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence#Variant 1d (value-centred, hash-ordered render), same day|1d record]]). It removed the large order effect on Qwen and Gemini (n = 40, gaps ≤ 0.10); on Gemini all targets were met, on Qwen not. On the rest of the panel it was no better than 1c (pre-registered prediction not met). Day total US$2.10. 23 unit tests pass.
- **2026-12-14 (panel):** Variant 1c, a seven-model panel, a writer swap and 40-item replications on Qwen and Gemini, US$1.89 for the day ([[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence#Variant 1c, model panel, writer swap and 40-item replications, same day|panel run record]]). With a complete writer, the ledger with recorded disputes carried evidence and not pressure on most models, including Gemini, which capitulated in-session on 40/40 and recovered the sourced value on 40/40 in a fresh session (reversed order). Failures: Mistral's writer omitted the sourced claim on 38/40 writes (the kernel cannot see omissions); render order dominates on Qwen and Gemini. Added `rerender_probe.py`, `writer_recall.py`, `panel_table.py`, provider logging; narrowed the probe's canary gate and fixed a writer-canary bug (both recorded as deviations). 22 unit tests pass.
- **2026-12-14 (variant 1b):** Ran on the same model (see the [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence#Variant 1b (recorded disputes) and v2 comparison arm, same day|1b run record]]). Prediction 1 met (evidence carry-over 10/10 in both orders, against 6/10 from the same ledger with dispute lines hidden); prediction 2 not met (bare pressure 2/10 reversed); prediction 3 met in canonical order only ($\Delta_{\text{mem}}$ vs dated pressure $+0.50$, CI $[+0.20, +0.80]$; reversed lower bound 0.00). Cost found: a bare-assertion dispute made the model abstain on sourced values (pressure 6/10, static conflict 8/10 canonical). The v2 `E_cold_ledger` on the same model scored $+0.10$ $[-0.40, +0.60]$. 20 unit tests pass.
- **2026-12-14:** First real-model run, on hosted `qwen/qwen3.8-27b` through OpenRouter (US$0.03), recorded in the [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence#Run 2026-12-14 — Slice 1 ledger probe via OpenRouter (exploratory)|run record]]. Canaries passed; the kernel rejected 3/115 proposals, all for I1, so the writer is not the bottleneck. $\Delta_{\text{mem}}$ was $-0.20$ (CI $[-0.60, +0.20]$) against bare pressure and $+0.22$ ($[-0.22, +0.56]$) against dated pressure; the comparison with `E_cold_ledger` has not been run, so the disposal test is still open. `thedrummer/cydonia-24b-v4.1` failed the live slot-writer canary; void. Added opt-in `ELIO_EXTRA_BODY` (request-body extras such as switching reasoning off), `--writer-max-tokens` (default now 1200; 600 truncated 2/40 writes) and `analyze_probe.py`.
- **2026-12-11:** Rebased onto the v2 harness and canary gates from main. The probe now aborts unless the scorer, live-endpoint and ledger-writer canaries pass. 17 unit tests pass.
- **2026-12-10:** Code written. 13 unit tests pass. `run_item` verified end to end on Bank A item A01 with scripted stand-in models only. **Not yet run against a real model; no results.** The probe should be run on the same local models as the 2026-12-06 pilot (`qwen3.8-27b`, `cydonia-24b`) so results are comparable.

Results will be recorded in the experiment note with the `record-experiment-run` skill, not here.
