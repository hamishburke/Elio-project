---
title: Current State
type: status
status: active
created: 2026-12-04
updated: 2026-12-06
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

- What constitutes a sufficiently coherent persistent identity?
- How should beliefs be represented, evaluated and revised?
- How can we distinguish genuine belief revision from conversational accommodation?
- What learning signals could support values without merely reproducing an external reward function?
- How should objectives originate, persist, compete and expire?
- What does continuous availability mean in a practical runtime?
- How can context utility be measured?
- What should be built in-house versus delegated to existing frameworks?

## Immediate working priorities

1. Ground each research priority in the published literature before designing experiments. Done for cognitive autonomy on 2026-12-05, and for memory and context on 2026-12-06. All existing literature notes were verified against primary texts on 2026-12-06.
2. Pre-register and run the cross-session belief-persistence experiment, the flagship cognitive-autonomy experiment ([[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]; [[07 - Decisions/ADR-0004 - Prioritise Cross-Session Belief Persistence|ADR-0004]]).
   - Since 2026-12-06 ([[07 - Decisions/ADR-0005 - Proposal - Reframe Cross-Session Persistence Around the Memory Channel|ADR-0005]], accepted by the user), it asks whether *what persists is sensitive to reasons* across memory designs.
   - It is planned across Claude, OpenAI, DeepSeek and a local open-weight model, with in-house and hosted (Mem0, Zep) memory variants.
   - **Update 2026-12-06:** A local open-weight consolidation and base-model probe (`runs/2026-12-06-local-consolidation-probe/`) was executed across `qwen3.8-27b`, `cydonia-24b` and `mistral-7b-base`, illustrating a flaw in the unconditional estimand and status promotion in Level E, with initial pilot results favouring non-closing provenance ledgers (`E_cold_ledger`; 10 items, two local models, single run). [[07 - Decisions/ADR-0006 - Proposal - Decompose Persistence Estimands and Use Non-Closing Provenance Ledgers|ADR-0006]] is proposed to amend the estimand and memory factor before freezing the paid 4-provider run.
3. Run the four-condition factual experiment as a protocol shakedown of the harness, scoring and analysis, if still needed after the local M4 harness probe.
4. Investigate memory representations and objective-sensitive context construction. Initial counterfactual multi-objective and static-conflict probe completed on 2026-12-06 (`03 - Experiments/Memory and Context/runs/2026-12-06-objective-context-utility/`, [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]]); external benchmark evaluation (`LongMemEval`) remains next.
5. Let research and experiments identify the smallest useful implementation spike; avoid designing against an assumed existing runtime.

See [[Research Priorities]] for the active queue.

## Where current facts live

- Overall project stage and active priorities: this page.
- Code and repository inventory: [[05 - Implementation/Current Implementation]].
- Intended future work: [[05 - Implementation/Roadmap]].
- Accepted choices: [[07 - Decisions/Decision Index]].

Other notes should link to these records rather than maintain competing status summaries.

## Status discipline

This page is a summary, not a substitute for detailed records. Update it only when there is a meaningful change. Keep dated history in [[Project Evolution]] and decisions in the Decisions folder.
