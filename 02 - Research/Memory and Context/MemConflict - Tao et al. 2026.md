---
title: "MemConflict - Tao et al. 2026"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Zhen Tao, Jinxiang Zhao, Peng Liu, Dinghao Xi, Yanfang Chen, Wei Xu, Zhiyu Li]
year: 2026
doi: 10.48550/arXiv.2605.20926
url: https://arxiv.org/abs/2605.20926
tags: [benchmark, contradiction-handling, memory-conflict, temporal-validity, agent-memory, retrieval-evaluation]
related:
  - "[[Memory Consolidation and Revision]]"
  - "[[Temporal Knowledge]]"
  - "[[Provenance and Confidence]]"
  - "[[Experiment - Context Selection Utility]]"
---

# MemConflict - Tao et al. 2026

## Citation
Tao, Z., Zhao, J., Liu, P., Xi, D., Chen, Y., Xu, W., & Li, Z. (2026). *MemConflict: Evaluating Long-Term Memory Systems Under Memory Conflicts.* arXiv:2605.20926 (v1, 2026-05-20; cs.IR). Code and data: https://github.com/TaoZhen1110/MemConflict. Accessed: 2026-12-06. Version read: arXiv v1 full PDF. Preprint, not peer reviewed (it uses an unfilled ACM journal template). Found via web search on 2026-12-06.

**Possible conflict of interest:** co-author Zhiyu Li (MemTensor) is also first author of MemOS (reference [12] in the paper), which is the best-performing system in the evaluation. The paper does not discuss this.

## Research question
Can long-term memory systems retrieve, rank and use the *valid* memory when competing memories exist, and do the answers reflect correct memory handling?

## Method
- **Three conflict types** (Section 3, Figure 1): **dynamic** (a later true update supersedes an earlier state), **static** (a later *false* contradiction should not overwrite a stable fact, built only over invariant attributes such as birthplace or education; Section 3.3.3), and **conditional** (several values are valid under different conditions).
- **Data** (Sections 3.3-3.7): simulated multi-session histories generated from structured user profiles with evolving states; semantically similar distractors from related entities injected; direct and implicit queries. 12 instances (virtual users), on average 52.33 sessions, about 204k tokens and 124.33 queries per instance (Table 2). Conflict distances 5-49 sessions. Metrics macro-averaged over conflict types.
- **Metrics** (Section 3.6): black-box answer accuracy (AA); white-box success at retrieving the gold memory in the top 3 (SEH@3) and a rank score (SRS); update-order consistency (UOCS, dynamic); conflict recognition score (CRS, static); evidence utilisation gap (EUG). Judging is LLM-based (judge prompt in the appendix).
- **Systems** (Section 4.1): A-Mem, LangMem, Letta, MemOS, Mem0, Memobase, run with default designs under a common protocol.

## Main findings
- No system dominates. Average AA ranges from 0.28 (LangMem) to 0.55 (MemOS) (Table 3).
- **Static conflicts are hardest**: static AA ranges from 0.19 to 0.44. Systems tuned for updating (LangMem: best dynamic AA, 0.50) are weak on static (0.19) and conditional (0.16) (Table 3, Section 4.3.1). Interpretation of the authors: stronger updating mechanisms do not preserve stable facts.
- **Conflict recognition is low for all systems**: best CRS 0.25. Memobase has relatively high static AA (0.42) but the lowest CRS (0.07), so a system can output the right value without recognising the contradiction (Section 4.3.1).
- Mem0 is good on conditional (0.77) but poor on dynamic (0.12) conflicts (Table 3).
- Removing distractors, using direct rather than implicit queries, shorter histories and smaller conflict distances all improve performance (Section 4.4). With implicit queries, "systems cannot rely only on lexical overlap" (Section 4.4.4).
- Failures come from both missing supporting memories and not using retrieved memories (Section 4.5.2, Table 7).

## Limitations
- Simulated users and dialogues; small number of instances (12), though with many queries each. The authors acknowledge the simulation and limited system coverage (Conclusion).
- In static conflicts the later statement is false *by construction*; the dialogue may not contain cues that a reasonable agent could use to prefer the earlier fact, other than the attribute being invariant. What counts as correct therefore partly depends on the designers' rules.
- LLM judge; the possible conflict of interest noted above.
- Recent preprint; not yet independently replicated.

## Critical assessment
*Interpretation.* MemConflict is the closest published work to the vault's concern, and it sharpens the gap rather than closing it. It separates three things that "contradiction handling" lumps together, and it shows that policies like "newest wins" (which help dynamic conflicts) actively hurt static conflicts, because a later false statement overwrites a stable truth. That is exactly the failure an agent with *reason-responsive* belief revision should avoid, and it is the empirical version of the vault's worry that "old preferences may be treated as permanent" or, conversely, that a stable belief is overwritten by the latest assertion. What MemConflict does not supply is a mechanism: it evaluates whether a system resists a false update, not how it should weigh evidence. The static-conflict design also shows how hard it is to define ground truth for revision without provenance: the benchmark encodes "invariant attribute" as the reason to resist, which is a type-based prior rather than evidence weighing.

## Relevance to Elio
- Directly answers the vault's prior-art question: contradiction is now benchmarked with a distinction between true updates and false contradictions. Current systems handle these unevenly and rarely recognise the conflict explicitly. This supports reframing the gap in [[Literature Synthesis - Persistent Agency Prior Art]] from "unmodelled" to "modelled as recency, without evidence weighing".
- [[Memory Consolidation and Revision]] and [[Provenance and Confidence]]: the static/dynamic distinction maps onto Elio's need to distinguish a change in the world from a lower-quality claim; provenance and source reliability are the obvious missing inputs.
- [[Experiment - Context Selection Utility]]: include static-conflict items (a later, less reliable contradiction) as well as dynamic updates, so that a recency-favouring strategy is not rewarded by construction. Measure retrieval of the gold memory (white-box) separately from answer accuracy, as MemConflict does.
- Bears on the cognitive-autonomy line ([[Knowledge Conflicts Survey - Xu et al. 2024]]): this is the memory-side counterpart of context-versus-parametric conflict.

## Useful quotations or passages
- "static conflicts arise when a later false contradiction should not overwrite a stable fact" (Figure 1 caption)
- "a system may return the correct stable value without explicitly recognizing the underlying contradiction" (Section 4.3.1)
- "Evaluating only direct queries may therefore overestimate memory robustness in realistic user interactions." (Section 4.4.4)

## Related
- [[MemoryAgentBench - Hu et al. 2025]]
- [[Zep - Rasmussen et al. 2025]]
- [[A-MEM - Xu et al. 2025]]
- [[Mem0 - Chhikara et al. 2025]]
