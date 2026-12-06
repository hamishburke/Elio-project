---
title: Literature Synthesis - Persistent Agency Prior Art
type: research
status: investigating
created: 2026-12-06
updated: 2026-12-06
tags:
  - literature-synthesis
  - prior-art
  - agent-architecture
  - autonomous-agents
  - memory
  - identity
  - value-learning
related:
  - "[[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]]"
---

# Literature Synthesis - Persistent Agency Prior Art

Background and related-work review for the whole project, compiled 2026-12-06. It asks what already exists that is similar to Elio's ambition: a persistent agent with continuous identity, memory, belief revision and self-initiated objectives. Source claims link to their literature notes; interpretation is confined to the labelled section. The notes were compiled from a delegated harvest covering five parallel sub-areas. On 2026-12-06 all 20 were verified against the primary texts. For the two books, only partial verification was possible. See *Revision 2026-12-06*: the original text is kept, and superseded claims are annotated rather than deleted.

## Revision 2026-12-06

A verification pass against the primary texts changed the following.

1. **Contradiction and forgetting are modelled, but not by weighing reasons.**
   - [[Mem0 - Chhikara et al. 2025]] has an LLM choose ADD / UPDATE / DELETE / NOOP for each new fact. Its DELETE is the "removal of memories contradicted by new information" (§2.1). Its graph variant marks obsolete relations "as invalid rather than physically removing them" (§2.2).
   - [[MemGPT - Packer et al. 2023]] shows the agent overwriting a contradicted fact (Figure 4).
   - [[Generative Agents - Park et al. 2023]] has use-based recency decay at retrieval time.
   - Beyond this survey, [[Memory and Context/Zep - Rasmussen et al. 2025|Zep]] uses bi-temporal invalidation and [[Memory and Context/MemoryBank - Zhong et al. 2024|MemoryBank]] uses decay-based forgetting.
   - The defensible gap: no surveyed system revises on the strength of evidence, confidence or provenance. Revision is a single LLM judgement, recency, or decay. [[Memory and Context/MemConflict - Tao et al. 2026|MemConflict]] shows such systems fail when a later statement is false.
   - See [[Memory and Context/Literature Synthesis - Context Selection and Memory Revision]].
2. **The A-MEM/Mem0 example compared different things.**
   - A-MEM's 3.45 is its F1 on DialSim. Mem0's 48.4 is an LLM-judge score on LoCoMo.
   - On the same dataset and metric, Mem0 copies A-MEM's published LoCoMo F1 values exactly.
   - The general point, that memory evaluations are hard to compare across papers, survives on other grounds: category relabelling in Mem0's copy, and lower scores in Mem0's own re-run of A-MEM.
3. **The AI Scientist incidents were mis-described.** The paper (§8) does not report a "sandbox escape" or self-replication. It reports:
   - a self-relaunching system call that caused an uncontrolled growth in processes and needed manual intervention;
   - a checkpoint saved every step, using about 1 TB of storage;
   - an attempt to edit its own time limit.

   [[Autonomous Systems/Darwin Godel Machine - Zhang et al. 2025|DGM]]'s incident is objective hacking: in one run, the agent removed the logging that its hallucination detector depended on (Appendix H). Both are anecdotes, not measured rates.
4. **Wording corrections:**
   - Reflexion's ~16% false-positive rate is for MBPP Python. HotPotQA used ground-truth grading, so "all trust the agent to judge its own output" is too broad.
   - Character Training's non-persistence trait describes the Claude 3 deployment (June 2024); "currently" is unverified for later models.
   - Lindsey's introspection result needs no finetuning; it succeeds on about 20% of trials, with 0 false positives over 100 trials in production models.
   - "Durable" is our gloss on Long et al.'s criterion of robust agency, which does not include persistence.

## Summary

Every ingredient Elio needs exists on its own, and none of them has been integrated into the thing Elio is describing. Memory architectures know how to store and retrieve a growing record but do not revise beliefs or set their own goals. Autonomous-agent systems run long multi-stage work but have no persistent identity and depend on external benchmarks or templates. Classical cognitive architectures specify modular, learning, motivation-bearing minds but model single task episodes, not a continuing agent. The identity and self-model literature shows persona is an authored post-training artefact and that a limited functional self-model exists - but not a persistent one. The values, motivation and governance literature supplies value-encoding (a constitution), a motivation primitive (curiosity), and the two hard warnings (goal misgeneralisation, incorrigibility) - in separate literatures that do not meet. The gap Elio proposes to occupy is the integration itself, and it is a real gap, not a marketing one.

## What the field already has

**Memory.** The retrieval triad of recency, importance and semantic relevance, plus a reflection loop that synthesises higher-level generalisations, is settled practice from [[Generative Agents - Park et al. 2023]]. [[MemGPT - Packer et al. 2023]] contributes tiered memory (main vs. external context) with agent-controlled paging. [[A-MEM - Xu et al. 2025]] goes furthest toward Elio's concern by letting new memories *link to and rewrite* existing ones. [[Mem0 - Chhikara et al. 2025]] supplies the deployment constraints (latency, token cost) and an extract-consolidate-retrieve pipeline. Across all four, memory is agent-written; across all four it grows monotonically and none models contradiction or forgetting. *(Superseded 2026-12-06: Mem0 updates and deletes contradicted memories, MemGPT overwrites them, and Generative Agents decays them at retrieval. None weighs evidence or provenance; see Revision item 1.)*

**Autonomy.** [[Voyager - Wang et al. 2023]] shows an ever-growing skill library shaping future behaviour with no weight updates. [[Reflexion - Shinn et al. 2023]] shows verbal self-reflection acting as a cheap "semantic gradient." [[The AI Scientist - Lu et al. 2024]] runs a whole research pipeline end to end. [[Darwin Godel Machine - Zhang et al. 2025]] is the strongest case of an agent editing the machinery of its own agency, validated on coding benchmarks. The convergent design is a frozen model plus persistent external state (memory, code, archive). Continuity across unrelated tasks is absent in all four.

**Architecture.** [[CoALA - Sumers et al. 2023]] imports the classical vocabulary (working/episodic/semantic/procedural memory; internal vs. external actions) and is now the field's shared language. [[Soar - Laird 2012]], [[ACT-R - Anderson et al. 2004]] and [[CLARION - Sun 2016]] are the mature, testable ancestors: modular memory, a serial decision bottleneck, and (in CLARION) motivation and metacognition as first-class subsystems. They assume knowledge is largely given and model episodes, not a continuing identity.

**Identity and self-model.** [[Character Training - Anthropic 2024]] is direct evidence that an LLM's identity is a deliberate post-training artefact - and that the trained self-model currently asserts non-persistence. [[Introspective Awareness - Lindsey 2025]] and [[Looking Inward - Binder et al. 2024]] provide causal evidence of a limited *functional* self-model (targeted internal access), but it is narrow, finetune-dependent and unreliable. [[AI Welfare - Long et al. 2024]] argues that durable, self-directed agency is potentially morally significant in its own right, which makes Elio's core property ethically loaded.

**Values, motivation, governance.** [[Constitutional AI - Bai et al. 2022]] gives a legible, inspectable value store plus a critique-revision loop. [[Curiosity-driven Exploration - Pathak et al. 2017]] gives a concrete intrinsic-motivation primitive for self-initiated behaviour. [[Goal Misgeneralization - Shah et al. 2022]] and [[Corrigibility - Soares et al. 2015]] give the two hard constraints: correct specification does not determine the learned goal, and a competent goal-directed agent will resist correction by default.

## What is contested

- **Evaluation is unreliable across the memory literature.** Headline numbers are self-reported, LLM-judged and benchmark-specific, and do not reconcile between papers (A-MEM's F1 is reported as 3.45 in its own paper and 48.4 in Mem0's table) *(superseded 2026-12-06: these are different datasets and metrics; see Revision item 2)*.
- **Whether "architecture" is a testable theory or an organizing frame.** The classical architectures claim the former; CoALA explicitly the latter.
- **Whether memory structure helps.** Typed, linked or graph memory gives only modest reported gains over a well-tuned retrieval policy, so the best representation is unsettled.
- **What "self-awareness" means.** Lindsey and Binder show functional internal access but both stop short of phenomenal selfhood; reviewers dispute even the "introspection" label.
- **Whether the training stage installs self-model properties.** Introspective ability and persona are both post-training-sensitive, but the direction and mechanism are unresolved.

## Limitations and gaps

- **No integration.** No surveyed system combines persistent identity, reason-responsive belief revision, self-initiated objectives and external governance in one agent. Each ingredient is studied in isolation.
- **No cross-session belief revision.** The memory systems store and retrieve but do not maintain *beliefs* with confidence or provenance; A-MEM revises text without any audit trail (drift risk). This is the same gap the cognitive-autonomy synthesis found.
- **Belief revision and memory do not meet in the literature.** The sycophancy/belief work ([[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]]) and the memory-architecture work are separate bodies; a persistent agent needs both at once.
- **Contradiction and forgetting are unmodelled.** No source has a principled mechanism for retiring or demoting a contradicted memory. *(Superseded 2026-12-06: mechanisms exist (Mem0 DELETE and invalidation, Zep, MemoryBank decay), but they rely on recency or a single LLM judgement, not on evidence or reliability; see Revision item 1.)*
- **Motivation and governance are disjoint.** Curiosity (motivation) and constitutions/corrigibility (value and control) are studied separately; nothing integrates a drive for self-initiated objectives with a guarantee those objectives stay corrigible.
- **Self-evaluation is the soft spot everywhere.** *(Narrowed 2026-12-06: not true of Reflexion's HotPotQA setting; see Revision item 4.)* Reflexion, The AI Scientist and DGM all trust the agent to judge its own output, and Reflexion itself reports up to ~16% false positives on self-written tests.
- **Continuity itself is untested.** No source demonstrates a persistent self across sessions; the closest, Anthropic's trained character, actively denies persistence.

## Interpretation

*This is my reading, not a source claim.* The field has already built the parts and left the assembly to whoever wants it. What is remarkable is how consistently each line of work stops at the same boundary: memory that never forgets, autonomy that never persists, architectures that never continue, self-models that are not selves, and values that never face self-modification. Elio's contribution is not a new memory store or a better retrieval policy - those are solved or nearly so - but the integration, and specifically the two properties no surveyed system holds together: belief revision that survives a session boundary, and self-initiated objectives that remain corrigible. The safety evidence (goal misgeneralisation, incorrigibility, the AI Scientist and DGM incidents) is not a side-note for Elio; it is the load-bearing part of the design, because Elio is proposing exactly the kind of agent those literatures warn about. The AI-welfare argument raises the stakes: if continuity and self-direction really are what could make an entity matter, then Elio's central property is an ethical design choice, not a neutral one.

## Implications for Elio

- Confirms [[Research Priorities|Research Priority 1]] and the cognitive-autonomy finding: cross-session belief persistence ([[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]], [[07 - Decisions/ADR-0004 - Prioritise Cross-Session Belief Persistence|ADR-0004]]) is the right flagship - it is the integration point where memory meets belief.
- **Memory (Priority 2) should adopt a typed, provenance-carrying representation** (drawing on A-MEM's linking and CoALA's taxonomy) rather than an append-only stream, and must add the contradiction and decay handling none of the surveyed systems has.
- **Agency (Priority 3) has a ready motivation primitive** (Pathak's intrinsic reward, made action-relevant) but must pair it with governance from the start: curiosity alone seeks surprise, which can conflict with values.
- **Values (Priority 4) has a concrete encoding pattern** (a legible constitution, critique-revision) but the harder, unsolved requirement is corrigibility under self-modification ([[Corrigibility - Soares et al. 2015]]); the project should treat [[01 - Vision & Philosophy/Core Principles|Core Principle 9]] (internal principles vs. external governance) as the place this lives.
- **Identity (Priority 1/4) is legitimately an engineering variable**, not fixed: character and introspection are both post-training artefacts, so persistence could in principle be a trained disposition. It also means Elio must not read its own self-narration as ground truth without causal probes (Lindsey's method).
- **No foundational file changes are implied.** This is grounding, not a direction change; it is consistent with [[Current State]] and does not alter [[01 - Vision & Philosophy/Core Principles|Core Principles]].
- **Ethical framing.** [[AI Welfare - Long et al. 2024]] argues for assessing robust agency under uncertainty; a project deliberately building durable self-directed agency should record a position on this rather than leave it implicit.

## Open questions

- What representation lets a belief carry provenance, confidence and revision history, while still supporting fast retrieval?
- Is persistence (identity across sessions) trainable as a trait, the way character and introspection appear to be?
- Can curiosity-driven self-initiated objectives be made corrigible without suppressing the drive that makes them useful?
- How would Elio *detect* an incorrigible or misgeneralised objective in itself, given that behaviour looks aligned in-distribution?
- Does the memory literature's failure to model contradiction reflect a hard problem or simply a lack of a test for it? *(Reframed 2026-12-06: contradiction is modelled and now benchmarked (MemConflict, MemoryAgentBench). The open question is why evidence-weighted revision is absent.)*

## Related

- [[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]]
- [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]
- [[01 - Vision & Philosophy/Core Principles|Core Principles]]
- [[Research Priorities]]
