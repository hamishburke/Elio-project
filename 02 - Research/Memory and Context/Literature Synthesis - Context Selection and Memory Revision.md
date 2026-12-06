---
title: Literature Synthesis - Context Selection and Memory Revision
type: research
status: investigating
created: 2026-12-06
updated: 2026-12-06
tags:
  - literature-synthesis
  - memory
  - retrieval
  - context-management
  - belief-revision
related:
  - "[[06 - Knowledge & Memory/Context Selection]]"
  - "[[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]]"
  - "[[02 - Research/Literature Synthesis - Persistent Agency Prior Art]]"
  - "[[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]]"
---

# Literature Synthesis - Context Selection and Memory Revision

This note grounds Research Priority 2 (persistent memory and objective-sensitive context construction) in the literature. It was compiled on 2026-12-06 from 13 new literature notes, each written from the full paper text, and the four existing memory-architecture notes. Each source claim links to its note, where the section and table references are recorded. My interpretation appears only in the labelled section.

On 2026-12-06 I re-checked a sample of figures against the PDFs: Lost in the Middle's closed-book baseline, Zep's LongMemEval score, MemConflict's LangMem scores and the Zep row of MemoryAgentBench. Other figures rely on the literature notes.

## Summary

The project's central memory question asks whether context selection can be optimised for downstream answer quality rather than for recency or similarity. That question has partial prior art, a known set of confounds and a ready benchmark.

- **Selecting for downstream utility already works when there is supervision.** It has been done with a gold answer at training time ([[REPLUG - Shi et al. 2024]], [[RECOMP - Xu et al. 2024]]) and with distilled relevance and support judgements ([[Self-RAG - Asai et al. 2023]]).
- **What is open is narrower:** selection conditioned on the current objective, with no gold answer, inside a persistent agent's own memory.

The working argument also faces real counter-evidence. When the history fits in the context window, reading all of it often beats selective retrieval. Seen from the memory side, published systems do retire contradicted memories. But they do so by recency ("newest wins") or by decay, never by weighing the reasons behind a contradiction, and they fail when a later statement is false.

## What is established

**Where context sits matters as much as what it contains.**
- [[Lost in the Middle - Liu et al. 2024]] finds accuracy is U-shaped in the position of the relevant document. For GPT-3.5-Turbo with 20–30 documents, a relevant document in the middle scores below the 56.1% closed-book baseline. Adding documents beyond about 20 barely helps the reader, even as retriever recall keeps rising.
- [[Long-Context LLMs Meet RAG - Jin et al. 2024]] finds accuracy follows an inverted U as more passages are added. Hard negatives from stronger retrievers hurt more than random ones.

**Irrelevant but similar context actively hurts.** [[Distracted by Irrelevant Context - Shi et al. 2023]] shows that one off-topic sentence degrades reasoning. The most damaging distractors share topic, entity names and number range, which is exactly what a similarity retriever prefers.

**Utility-supervised selection beats similarity.**
- REPLUG trains a retriever on how much each document raises the likelihood of the gold answer under a frozen language model.
- RECOMP compresses retrieved text to roughly 5% of its tokens at small cost, and may return nothing at all.
- Self-RAG learns when to retrieve and whether a passage supports the answer.

All three need a gold answer or a teacher model's judgements.

**Long-term memory has standard benchmarks.**
- [[LongMemEval - Wu et al. 2025]] covers knowledge updates, temporal reasoning and abstention. Its histories can be extended to about 115k or 1.5M tokens, and it supplies oracle evidence labels. Reading strategy alone moves accuracy by up to 10 points even with perfect retrieval.
- [[LoCoMo - Maharana et al. 2024]] is shorter and has no category for knowledge updates.
- [[MemoryAgentBench - Hu et al. 2025]] adds "selective forgetting". BM25 beats every embedding retriever overall, so a weak embedding retriever is a straw-man baseline.

**Temporal invalidation and forgetting exist as mechanisms.**
- [[Zep - Rasmussen et al. 2025]] stores validity intervals in both world time and system time. When an LLM detects a contradiction, Zep invalidates the older fact but keeps it, so "newest wins".
- [[MemoryBank - Zhong et al. 2024]] uses an Ebbinghaus-style decay curve that recall resets.
- [[Mem0 - Chhikara et al. 2025]] supports UPDATE and DELETE operations.

## What is contested

- **Long context or selection?** [[RAG or Long-Context - Li et al. 2024]] finds long-context reading beats top-5 similarity RAG on average when everything fits. Changing a single word in a synthetic query can flip which method wins. LongMemEval finds the opposite at scale: long-context readers lose 30–60% against reading only the evidence. Which method wins depends on history length relative to the window, on query wording, and on reader strength.
- **Whether structured memory helps.** Zep reports 71.2% against 60.2% for full context on LongMemEval with gpt-4o. But it scores 7.0 on MemoryAgentBench's single-hop forgetting task, and the paper has no ablation of its invalidation mechanism. These evaluations are vendor-run or benchmark-specific and do not reconcile.
- **Which conflicts should overwrite.** [[MemConflict - Tao et al. 2026]] distinguishes three kinds of conflict:
  - **dynamic:** a true update;
  - **static:** a later false contradiction that should not overwrite;
  - **conditional:** both statements may hold, depending on circumstances.

  Systems tuned to apply updates fail on static conflicts: LangMem scores about 0.50 on dynamic and 0.19 on static. Explicit conflict recognition is at most 0.25 for any system. One co-author of the paper leads the top-scoring system, and the paper does not disclose this.

## Limitations and gaps

- **No objective-conditioned selection without a gold answer.** No source tests selection based on the agent's current objective when no supervision is available at retrieval time. This is the part the vault can still claim as its own.
- **Revision weighs time, not reasons.** Every surveyed revision mechanism retires a memory by recency, decay or an LLM's contradiction call. None weighs the reliability or provenance of the contradicting statement, and none reliably resists a false update.
- **Memory and belief research are converging, but only recently.** The cross-session sycophancy studies ([[02 - Research/Cognitive Autonomy/Memory-Induced Sycophancy (MIST) - Bensal et al. 2026|MIST]], [[02 - Research/Cognitive Autonomy/Persistent Sycophancy in Stateful Agents (PASB) - Mao et al. 2026|PASB]]) show that memory systems which keep user turns and drop the assistant's corrections turn accommodation into durable state. That is a memory-design failure with a belief-revision consequence.
- **Evaluation uses LLM judges and is version-unstable.** The numbers in MemoryAgentBench and MIST changed between arXiv versions. Headline comparisons between systems from different papers are not commensurable.

## Interpretation

*This is my reading, not a source claim.*

The vault's working argument says objective-sensitive selection should beat recency and similarity. It is plausible, but it is aimed at the wrong comparison. The bar is not similarity retrieval. It is (1) a generic LLM reranker and (2) full-context reading where the history fits. A gain over similarity that disappears against a reranker would show only that LLM judgement helps, not that conditioning on the objective helps.

The stronger and more distinctive Elio question sits where memory meets belief revision: *what should a memory do with a contradiction?* The literature has "newest wins" and decay, and MemConflict shows that "newest wins" is exactly how a persistent agent becomes durably sycophantic. A memory that stores provenance and weighs the reasons for a revision is both the missing mechanism here and the mechanism the cognitive-autonomy work needs. The two priorities point at the same component.

## Implications for Elio

- **[[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]] needs specific additions before pre-registration:**
  - **Benchmark.** Reuse LongMemEval as the external benchmark. Add a small Elio-built set with semantically indirect evidence, static-conflict items and retriever-specific hard negatives.
  - **Baselines:**
    - recency;
    - MemoryBank-style decay;
    - Generative Agents' recency × importance × relevance score;
    - BM25 and a strong embedding retriever;
    - an LLM reranker;
    - no memory;
    - full context where it fits;
    - an oracle that combines evidence labels with REPLUG-style per-memory utility labels.
  - **Controls:**
    - a single ordering rule across conditions;
    - a curve of results across context budgets rather than a single budget;
    - a frozen reader prompt;
    - a judge from a different model family than the selector, plus a human spot-check;
    - counterfactual items to block answers the model already knows from pretraining.
- **Reframe the hypothesis.** Objective-sensitive selection should lose least relative to full context under a budget. It should be decisive when the history exceeds the window or when the evidence is indirect, not uniformly better.
- **Memory representation (Priority 2) should carry provenance and validity intervals,** following Zep's bi-temporal model. It should keep superseded beliefs rather than delete them, and it should decide supersession on evidence and source reliability, not recency alone. This is a proposal, not a decision.
- **The cross-session persistence experiment and this experiment converge.** See [[07 - Decisions/ADR-0005 - Proposal - Reframe Cross-Session Persistence Around the Memory Channel|ADR-0005]], which proposes making the memory channel a manipulated factor.
- **Correction to the prior-art synthesis.** Its claim that "no source has a principled mechanism for retiring or demoting a contradicted memory" is superseded by the evidence above. See the annotation in [[02 - Research/Literature Synthesis - Persistent Agency Prior Art]].
- **Update (later on 2026-12-06):** Added [[Sleep-time Compute - Lin et al. 2025]] (showing offline background rewriting reduces low-budget latency only for predictable queries and hardcodes destructive "prioritize new information" block replacement) and executed the initial counterfactual multi-objective & static-conflict probe in [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]] (demonstrating the *objective-similarity trap*, $0\%$ accuracy on provenance-stripped full context, and an inverted-U fixed-$k$ padding penalty).

## Open questions

- Can an agent estimate a memory's expected contribution to its current objective without a gold answer, and how would that be validated without circularity?
- Should a contradicted belief be demoted, retained alongside its rival, or invalidated, and on what evidence?
- Does a provenance-weighted memory resist static (false) updates without becoming stubborn on dynamic (true) ones?
- At what ratio of history length to window does selection start to beat full-context reading for current models?

## Related

- [[06 - Knowledge & Memory/Context Selection|Context Selection]]
- [[06 - Knowledge & Memory/Memory Consolidation and Revision]]
- [[06 - Knowledge & Memory/Provenance and Confidence]]
- [[06 - Knowledge & Memory/Temporal Knowledge]]
