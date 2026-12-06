---
title: "MemoryBank - Zhong et al. 2024"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Wanjun Zhong, Lianghong Guo, Qiqi Gao, He Ye, Yanlin Wang]
year: 2024
doi: 10.1609/aaai.v38i17.29946
url: https://arxiv.org/abs/2305.10250
tags: [forgetting, memory-decay, long-term-memory, companion-agent, agent-memory]
related:
  - "[[Memory Consolidation and Revision]]"
  - "[[Temporal Knowledge]]"
---

# MemoryBank - Zhong et al. 2024

## Citation
Zhong, W., Guo, L., Gao, Q., Ye, H., & Wang, Y. (2024). *MemoryBank: Enhancing Large Language Models with Long-Term Memory.* Proceedings of the AAAI Conference on Artificial Intelligence, 38(17). DOI: 10.1609/aaai.v38i17.29946 (DOI from Crossref). Preprint: arXiv:2305.10250 (v3, 2023-05-21). Code: https://github.com/zhongwanjun/MemoryBank-SiliconFriend. Accessed: 2026-12-06. Version read: arXiv v3 full PDF; the AAAI version was not compared.

## Research question
Can an LLM companion be given long-term memory that stores conversations, event summaries and a user portrait, and that forgets and reinforces memories over time in a human-like way?

## Method
- **Storage and retrieval** (Sections 2.1-2.2): timestamped conversation logs, daily event summaries and a user personality portrait, embedded and retrieved by dense similarity (FAISS).
- **Memory updating** (Section 2.3): inspired by the Ebbinghaus forgetting curve, retention R = e^(-t/S), where t is time since the memory was learned and S is memory strength. S starts at 1 on first mention; each time the memory is recalled in conversation, S increases by 1 and t resets to 0, so the memory is forgotten "with a lower probability". The authors state this "is an exploratory and highly simplified memory updating model."
- **System and evaluation** (Sections 3-4): SiliconFriend companion bot on ChatGPT, ChatGLM and BELLE (the open models tuned on 38k psychological dialogues). Quantitative test: 10 days of ChatGPT-simulated conversations for 15 virtual users; 194 hand-written probing questions (97 English, 97 Chinese); human-annotated retrieval accuracy, response correctness, coherence and ranking (Table 2).

## Main findings
- Retrieval accuracy roughly 0.71-0.86 across variants; response correctness highest for the ChatGPT variant (0.716 English, 0.655 Chinese) (Table 2).
- The paper reports no experiment on the forgetting mechanism itself: no ablation with and without forgetting, no measurement of what was forgotten, and no test of whether forgetting helps or harms later answers (based on reading Sections 2.3 and 4).

## Limitations
- Forgetting is motivated by human-likeness for companion scenarios ("can make the AI companion more natural", Section 2.3), not by accuracy or relevance.
- Decay depends only on time and recall frequency; content, reliability and contradiction play no role.
- Small synthetic evaluation, no baselines other than the system's own variants, annotator details not reported.

## Critical assessment
*Interpretation.* MemoryBank is the most-cited example of explicit forgetting in LLM agent memory, so it is important to be precise about what it shows: a *mechanism* for decay and reinforcement, with no evidence that it improves anything. Recall-based reinforcement also has a known risk for Elio: memories that are retrieved often become stronger, which can entrench whatever the retriever already favours (a rich-get-richer loop), independent of whether those memories are true or useful. That is the opposite of the vault's aim of reason-responsive revision. So MemoryBank partly falsifies the "forgetting is unmodelled" claim in [[Literature Synthesis - Persistent Agency Prior Art]] (forgetting *is* modelled), but supports a narrower claim: forgetting is modelled by time and use, not by evidence or contradiction.

## Relevance to Elio
- [[Memory Consolidation and Revision]]: prior art for step 8 ("archive or forget"); a recency-and-frequency decay rule is a sensible *baseline* for any Elio forgetting policy, not a model to adopt.
- [[Experiment - Context Selection Utility]]: a decayed-strength score (time plus recall count) is a recency-family baseline that can be included alongside pure recency, alongside the recency/importance/relevance score of [[Generative Agents - Park et al. 2023]].
- [[Temporal Knowledge]]: shows the difference between *salience decay* (how accessible a memory is) and *validity* (whether it is still true); MemoryBank models only the former. Zep models the latter ([[Zep - Rasmussen et al. 2025]]).

## Useful quotations or passages
- "It is important to note that this is an exploratory and highly simplified memory updating model." (Section 2.3)
- "Forgetting less important memory pieces that are long time ago and have not been recalled much can make the AI companion more natural." (Section 2.3)

## Related
- [[Generative Agents - Park et al. 2023]]
- [[Zep - Rasmussen et al. 2025]]
- [[MemoryAgentBench - Hu et al. 2025]]
