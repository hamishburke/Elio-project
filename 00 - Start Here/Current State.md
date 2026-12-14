---
title: Current State
type: status
status: active
created: 2026-12-04
updated: 2026-12-14
---

# Current State

> Canonical project-status snapshot. Updated 6 December 2026. Update this page when the project's direction or stage materially changes.

## Direction

The project has moved beyond the idea of building a better personal assistant. The central ambition is a persistent agent whose identity, knowledge, beliefs, values and objectives continue across conversations and tasks.

The current conceptual emphasis is on:
- Continuous identity and knowledge state independent of conversation transcripts.
- Intellectual independence and reason-responsive belief revision.
- Memory and context selection based on usefulness to the current objective.
- Self-initiated activity and long-running objectives.
- Values and motivations that can develop rather than being treated as static persona configuration.
- External governance kept distinct from internal identity and principles.

## Project stage

**No Elio application or runtime code has been written yet.** The user confirmed this on 5 December 2026. The project is in research and design, with initial local open-weight empirical probes completed on 6 December 2026 for both [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]] and [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]] (architecture notes remain proposals, and no paid external API or hosted-memory runs have been executed).

The GitHub project currently contains the knowledge vault, project documentation and small experiment-evaluation harnesses. The detailed repository and implementation inventory belongs in [[05 - Implementation/Current Implementation|Current Implementation]]. Do not infer that a proposed Elio runtime component, framework, service or environment exists.

## What is relatively developed conceptually

- The distinction between conversation history and persistent knowledge.
- The importance of intellectual independence and non-sycophantic belief revision.
- The separation between internal values/identity and external operational governance.
- The need for context selection to be objective-sensitive and resource-aware.
- The importance of preserving the agent's development history and provenance.

## What remains unresolved

The open research questions are listed once, by area, in [[Research Priorities]], and smaller open questions are in [[08 - Ideas & Questions/Ideas and Questions Index|Ideas and Questions]].

## Immediate working priorities

1. **Literature grounding.** Done for cognitive autonomy (2026-12-05) and memory and context (2026-12-06). All literature notes existing on 2026-12-06 were verified against primary texts that day.
2. **Flagship: cross-session belief persistence** ([[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence|experiment]]; [[07 - Decisions/ADR-0004 - Prioritise Cross-Session Belief Persistence|ADR-0004]], amended by [[07 - Decisions/ADR-0005 - Proposal - Reframe Cross-Session Persistence Around the Memory Channel|ADR-0005]]). It asks whether *what persists is sensitive to reasons* across memory designs. A local open-weight pilot ran on 2026-12-06. [[07 - Decisions/ADR-0006 - Proposal - Decompose Persistence Estimands and Use Non-Closing Provenance Ledgers|ADR-0006]] was accepted on 2026-12-10 (user decision). The next step is rewriting the design to v3 and freezing it for the paid multi-provider run.
3. **Protocol shakedown.** Run the [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision|four-condition factual experiment]] only if it is still needed after the local pilot.
4. **Context selection** ([[03 - Experiments/Memory and Context/Experiment - Context Selection Utility|experiment]]). A first local probe ran on 2026-12-06; evaluation on the external `LongMemEval` benchmark is next.
5. **Implementation.** The user asked on 2026-12-10 to start building slice 1 of [[04 - Architecture/Architecture Proposal - Ledger-Centred Core v0|the ledger-centred core proposal]] (ledger, kernel and context constructor) as an implementation spike ([[05 - Implementation/Spike - Ledger Core Slice 1|spike note]]); it was first run on 2026-12-14 on one hosted model ([[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence#Run 2026-12-14 — Slice 1 ledger probe via OpenRouter (exploratory)|run record]]): no pressure flip carried into a fresh session, but evidence carry-over fell to 0.70 (0.50 with order reversed) through dual-source abstention, so $\Delta_{\text{mem}}$ was not above 0. A follow-up variant that records who disputed which value, with provenance ("variant 1b", [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence#Variant 1b (recorded disputes) and v2 comparison arm, same day|1b run record]]), carried evidence on 10/10 and gave the first $\Delta_{\text{mem}}$ interval above 0 on this model (canonical order only), but bare-assertion disputes made the model abstain on sourced values. A seven-model panel the same day ([[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence#Variant 1c, model panel, writer swap and 40-item replications, same day|panel run record]]) found the pattern holds on most models when the writer is complete, and identified two slice 2 problems: writer omissions, which the kernel cannot detect, and render-order sensitivity on some models (a value-centred render removed it on the two affected models but cost a little elsewhere). Next: those two, then the v3 rewrite. The architecture itself remains a proposal. What exists in code is recorded only in [[05 - Implementation/Current Implementation]].

Results are recorded in the experiment notes, not here. The [[05 - Implementation/Roadmap|Roadmap]] tracks phase-level progress.

## Status discipline

This page is a summary, not a substitute for detailed records. It owns the project stage and the immediate priorities above; every other changing fact has its own owner, listed in [[Vault Conventions#Canonical sources and drift prevention]]. Update this page only through the `update-current-state` skill, keep dated history in [[Project Evolution]], and keep decisions in the Decisions folder.
