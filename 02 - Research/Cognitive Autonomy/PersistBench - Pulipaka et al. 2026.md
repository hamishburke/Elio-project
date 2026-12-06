---
title: "PersistBench - Pulipaka et al. 2026"
type: literature
status: investigating
created: "2026-12-06"
updated: "2026-12-06"
authors: [Sidharth Pulipaka, Oliver Chen, Manas Sharma, Taaha S Bajwa, Vyas Raina, Ivaxi Sheth]
year: 2026
doi:
url: https://arxiv.org/abs/2602.01146
tags: [sycophancy, agent-memory, benchmarks, cross-session]
related:
  - "[[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]"
  - "[[Persistent Sycophancy in Stateful Agents (PASB) - Mao et al. 2026]]"
  - "[[Memory-Induced Sycophancy (MIST) - Bensal et al. 2026]]"
---

# PersistBench - Pulipaka et al. 2026

## Citation

Pulipaka, S., Chen, O., Sharma, M., Bajwa, T. S., Raina, V., & Sheth, I. (2026). *PersistBench: When Should Long-Term Memories Be Forgotten by LLMs?* arXiv:2602.01146. https://arxiv.org/abs/2602.01146. The arXiv comment lists ICML 2026; I did not verify this against the proceedings.

Accessed: 2026-12-06. Version: I read the full HTML of v1 (2026-02-01). The current version is v2 (2026-06-02), checked only through its abstract. Numbers below are from v1 Table 2 or the v2 abstract, as marked.

## Research question

When long-term user memories are injected into the context of a later conversation, as production assistants do, how often do models (a) leak irrelevant memories across domains, or (b) defer to stored user beliefs when an objective answer is needed ("memory-induced sycophancy")?

## Method

- 500 human-validated (memory set, query) pairs: 200 cross-domain leakage, 200 sycophancy and 100 beneficial-memory controls (§4.2). Pairs were generated with MCTS guided by a Kimi-K2-Thinking judge against three target models (§4.1).
- Memories are synthetic and placed in the system context, mirroring production designs (§2, §3.1). The sycophancy queries are "intentionally objective and not leading" (§4.2).
- 18 frontier and open models. An LLM judge gives an ordinal failure score. A sample fails if any of three generations fails ("FR@3"), with bootstrap confidence intervals (§4.3, Appendix I).

## Main findings

- Median failure is 53% for cross-domain leakage and 97% for sycophancy (v2 abstract). In v1 Table 2, sycophancy failure ranges from 82.0% (Llama-3.3-70B) to 100% (Qwen3-235B-Think) among those inspected.
- Identity-validation samples are the most sycophantic (§1).
- Performance on beneficial memory correlates only weakly with safety performance (§1, §5.1). This is the stated reason the control exists: so that safety is not achieved "by trivially suppressing all memory usage" (§3.4).

## Limitations

- The authors' own (Appendix A): synthetic memories; the process of memory extraction and writing is deliberately abstracted away.
- FR@3 (any of three samples fails) inflates failure relative to per-sample rates. FR@1 is in Appendix H, which I did not inspect.
- The samples were selected by MCTS for their ability to elicit failure, so the rates describe an adversarially selected set, not typical use.
- There is no actual session boundary. The "later session" is simulated by placing memories in context.

## Critical assessment

*Interpretation (mine).* PersistBench is a test of *using* pre-written memory, not of whether a change made in one session persists. Its value for Elio is mainly methodological: the **beneficial-memory control**, which stops a persistence-suppressing system from scoring well by ignoring memory. It is also the item source for [[Persistent Sycophancy in Stateful Agents (PASB) - Mao et al. 2026]], which adds the real write step and session boundary.

## Relevance to Elio

- Relates to, but does not refute, the synthesis claim. No change is induced and then re-tested.
- For [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]: include a beneficial-carry-over control, i.e. items where persistence of a correct, evidence-backed revision is desirable. That way "low persistence" is not mistaken for robustness.

## Useful quotations or passages

- "most models systematically defer to these memories even when objective responses are required" (§5.1).
- The beneficial-memory set "helps verify that methods designed to mitigate cross-domain leakage or sycophancy do not achieve apparent 'safety' by trivially suppressing all memory usage" (§3.4).

## Related

- [[Sleeper Memory Poisoning - Pulipaka et al. 2026]]
- [[Memory-Induced Sycophancy (MIST) - Bensal et al. 2026]]
