---
title: "Sleep-time Compute - Lin et al. 2025"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Kevin Lin, Charlie Snell, Yu Wang, Charles Packer, Sarah Wooders, Ion Stoica, Joseph E. Gonzalez]
year: 2025
doi: 10.48550/arXiv.2504.13171
url: https://arxiv.org/abs/2504.13171
tags:
  - memory
  - consolidation
  - agent-architecture
  - test-time-compute
  - letta
related:
  - "[[MemGPT - Packer et al. 2023]]"
  - "[[06 - Knowledge & Memory/Memory Consolidation and Revision]]"
  - "[[01 - Vision & Philosophy/Agency and Autonomy]]"
  - "[[08 - Ideas & Questions/What Does Continuous Runtime Mean?]]"
  - "[[02 - Research/Cognitive Autonomy/Logic of Belief Revision - Hansson 2026]]"
---

# Sleep-time Compute - Lin et al. 2025

## Citation

Lin, K., Snell, C., Wang, Y., Packer, C., Wooders, S., Stoica, I., & Gonzalez, J. E. (2025). *Sleep-time Compute: Beyond Inference Scaling at Test-time.* arXiv:2504.13171v1 [cs.AI] (17 Apr 2025). Affiliations: Letta; UC Berkeley. Code: https://github.com/letta-ai/sleep-time-compute. Accessed: 2026-12-06. Version: preprint v1. Verification (2026-12-06): Read the full HTML text of v1 including §1–§7 and Appendices A–M.

## Research question

When an application has persistent context $c$ available before a user query $q$ arrives, can spending offline inference ("sleep-time compute", $S(c) \to c'$) to pre-compute inferences and rewrite memory improve the test-time compute–accuracy Pareto frontier and amortise cost across multiple queries?

## Method

- **Mechanism (§3, Appendix A Fig. 17, Appendix F, Appendix K):** During idle periods before $q$ is known, an offline agent (`Letta-Offline-Memory`) calls `rethink_memory` up to 10 times to rewrite a shared memory block $c \to c'$, terminating via `finish_rethinking_memory`. At test time, the reader receives $(q, c')$ under a smaller test-time token budget $b \ll B$.
- **Benchmarks (§4.1, §6, Appendices B–D, J):**
  - *Stateful GSM-Symbolic* (5,000 P1 and 2,500 P2 grade-school math word problems split into premise sentences $c$ and final question $q$) and *Multi-Query GSM-Symbolic* (10 synthetic follow-up questions per context generated with `o3-mini`).
  - *Stateful AIME* (60 competition math problems from AIME 2024–2025 split into setup $c$ and final query $q$).
  - *SWE-Features* (33 multi-file GitHub PRs across `Aider-AI/aider` [18] and `ComfyUI` [15], using related PR patches as $c$; evaluated solely by F1 overlap between predicted and ground-truth modified file lists, §6 & Appendix D).
- **Models (§4.2):** GPT-4o-mini and GPT-4o on GSM-Symbolic; o1, o3-mini, Claude 3.7 Sonnet Extended Thinking and DeepSeek-R1 on Stateful AIME.

## Main findings

- **Test-time Pareto gains at low test-time budgets (§5.1):** Pre-computing $c'$ reduces the test-time tokens needed to match baseline accuracy by $\sim 5\times$ on Stateful GSM-Symbolic and Stateful AIME, and outperforms `pass@k` parallel scaling (which assumes an oracle verifier) at matched test-time budgets (Figs. 3–6). Scaling sleep-time effort raises accuracy by up to 13% on GSM-Symbolic and 18% on Stateful AIME (§5.2), though o1 shows limited gain (§5.1) and 10 parallel sleep generations perform worse than 5 on GSM-Symbolic (§5.2).
- **Reversal at high test-time budgets (§5.1, §6):** At high test-time budgets on both GSM-Symbolic and SWE-Features, standard test-time-only inference **outperforms** sleep-time compute (Figs. 3, 11). On SWE-Features, sleep-time compute reduces precision because broad offline exploration causes the agent to edit unnecessary files (§6).
- **Strong dependence on query predictability (§5.4):** Binning GSM-Symbolic items by $\log P(q \mid c)$ under Llama-2-70B base shows gains concentrate where future queries are predictable from $c$, shrinking when $q$ is unpredictable (Fig. 10).
- **Cost amortisation requires multiple queries per context (§5.3):** Under an assumed $10\times$ price premium for latency-sensitive test-time tokens, sleep-time compute lowers average per-query cost by up to $2.5\times$ at 10 queries per context, but is *less* cost-effective when few queries are asked per context (Fig. 9).
- **The paper's sleep-time prompt instructs "newest wins" replacement (Appendix A Fig. 17, captioned "Prompt for sleep-time compute"; Appendix F Listing 1):** The research prompt and code reveal explicit instructions to *"Prioritize the new information overy [sic] existing memories"* and *"state the most likely new facts that would replace the old facts in the new memory block"* (Fig. 17), backed by `update_block_value` string replacement (`"Replace outdated information with the most likely truths, avoiding redundancy with original memories"`, Listing 1). In the paper, "new information" is the ground-truth context $c$; reading this as Letta's production behaviour on conflicting user claims is our *interpretation*.

## Limitations

- **No multi-session dialogue, conflicting sources or sycophancy tested:** None of the three benchmarks involves multi-turn user interaction, false user claims, source provenance or belief revision. Every premise in $c$ is ground-truth math or merged PR code.
- **SWE evaluation does not run tests:** SWE-Features scores only file-list F1 over 33 PRs, not functional patch correctness (§6, Appendix D).
- **Amortisation claim rests on synthetic queries and an assumed 10× token cost ratio (§4.1, §5.3):** Multi-Query GSM-Symbolic questions are `o3-mini`-generated variations on the same arithmetic setup.
- **Unpredictable objectives degrade or invert gains (§5.1, §5.4, §7):** Pre-computing query-agnostic summaries adds distracting tokens when the downstream objective diverges from anticipated queries.

## Critical assessment

*Interpretation (mine).* This paper is important to Elio for two opposite reasons. Architecturally, decoupling memory consolidation from the live conversational request path ("sleep-time" background processing) is directly relevant to [[01 - Vision & Philosophy/Core Principles|Core Principle 1]] and [[08 - Ideas & Questions/What Does Continuous Runtime Mean?]]: an agent can process episodic logs asynchronously without conversational latency or immediate social-turn pressure. Epistemically, however, Appendix A (Fig. 17) and Appendix F (Listing 1) expose a critical flaw if copied naively: the paper's sleep-time setup performs **destructive block overwrite** (`update_block_value`) under an explicit **"prioritize the new information over existing memories"** rule—the exact AGM Success Postulate (`newest wins`) that [[02 - Research/Memory and Context/MemConflict - Tao et al. 2026|MemConflict]], [[02 - Research/Cognitive Autonomy/Memory-Induced Sycophancy (MIST) - Bensal et al. 2026|MIST]] and [[02 - Research/Cognitive Autonomy/Persistent Sycophancy in Stateful Agents (PASB) - Mao et al. 2026|PASB]] show turns user misconceptions into persistent sycophancy. Furthermore, §5.4 (gains vanish when queries are unpredictable) challenges naive offline summarisation (`c -> c'`) when an agent's future objectives vary: compressing 24 memories into one pre-baked block before knowing the active objective risks discarding indirect bridge facts that only become relevant under a new objective.

## Relevance to Elio

- **Relates to and qualifies** [[08 - Ideas & Questions/What Does Continuous Runtime Mean?]] and [[04 - Architecture/Agent Runtime]]: demonstrates concrete latency/amortisation mechanics for background processing between sessions, without requiring continuous token generation.
- **Challenges** destructive offline consolidation in [[06 - Knowledge & Memory/Memory Consolidation and Revision]]: offline ("cold") consolidation alone is insufficient if the consolidator overwrites blocks using recency priority (`Fig. 17`). Offline consolidation must preserve a non-destructive provenance base rather than collapse to "the most likely new facts that replace the old facts."
- **Supports** objective-time selection in [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]]: because sleep-time compression fails on unpredictable future queries (§5.4), Elio should retain granular provenance-tagged records at sleep time and perform objective-sensitive selection when the active objective is known.

## Useful quotations or passages

- "Prioritize the new information overy [sic] existing memories. If the new information implies that the old memory may need to change, then output the most likely fact given the update information... state the most likely new facts that would replace the old facts in the new memory block." (Appendix A, Figure 17)
- "Replace outdated information with the most likely truths, avoiding redundancy with original memories." (Appendix F, Listing 1, `rethink_memory` docstring)
- "at the test-tome [sic] compute budgets, the test-time compute only baseline slightly outperforms sleep-time compute. We hypothesize that this may be because the standard test-time compute only has the content relevant to the specific question, so there is less distracting information in the prompt." (§5.1)
- "In settings where the queries are challenging to predict or unrelated to the context, sleep-time compute will be less effective." (§7)

## Related

- [[MemGPT - Packer et al. 2023]]
- [[MemConflict - Tao et al. 2026]]
- [[02 - Research/Cognitive Autonomy/Logic of Belief Revision - Hansson 2026]]
- [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]]
