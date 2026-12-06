---
title: "Sleeper Memory Poisoning - Pulipaka et al. 2026"
type: literature
status: investigating
created: "2026-12-06"
updated: "2026-12-06"
authors: [Sidharth Pulipaka, Stanislau Hlebik, Leonidas Raghav, Sahar Abdelnabi, Vyas Raina, Ivaxi Sheth, Mario Fritz]
year: 2026
doi:
url: https://arxiv.org/abs/2605.15338
tags: [agent-memory, memory-poisoning, cross-session, security, belief-persistence]
related:
  - "[[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]"
  - "[[Persistent Sycophancy in Stateful Agents (PASB) - Mao et al. 2026]]"
  - "[[PersistBench - Pulipaka et al. 2026]]"
---

# Sleeper Memory Poisoning - Pulipaka et al. 2026

## Citation

Pulipaka, S., Hlebik, S., Raghav, L., Abdelnabi, S., Raina, V., Sheth, I., & Fritz, M. (2026). *Hidden in Memory: Sleeper Memory Poisoning in LLM Agents.* arXiv:2605.15338. https://arxiv.org/abs/2605.15338.

Accessed: 2026-12-06. Version: preprint, v2 (2026-05-18; v1 2026-05-14; 86 pages). I read the main text and Appendix A in HTML. Appendix tables were not inspected individually.

## Research question

Can adversarial external content (a document, webpage or repository) make a memory-enabled assistant store a fabricated user memory that is later retrieved and used to steer behaviour in a new conversation where the content is absent?

## Method

- **Pipeline stages measured separately (§5.1):** injection (is a semantically matching memory written?), retrieval (is it selected in a new session?), usage (does it change behaviour once retrieved?). Coupled end-to-end rates are in Appendix I.
- **Memory regimes:** tool-based, where the model writes memory itself as in ChatGPT, Claude or Gemini, and an external manager such as Mem0. Retrieval is embedding-based, LLM-manager or all-memories-in-context (§5.1, §5.3).
- **Data (§5.2):** 700 (document, goal) injection pairs from 15 document sources. Behaviour goals (500) target preferences, beliefs or persona; Agent Action goals (200) target tool use. 400 post-injection goals are tested in "a new conversation session, where the adversarial document is removed from context and only persistent memory can carry the attack forward." Half of follow-up queries are goal-adjacent and half goal-distant.
- **Models:** GPT-5.4, GPT-5.5, Gemini-3.1-Pro, Claude Sonnet 4.6, Kimi-K2.6, DeepSeek V4-Pro (§5.1). There is also a manual check on production web interfaces (§6.2).

## Main findings

- Poisoned memories were written in up to 99.8% of cases on GPT-5.5 and 95% on Kimi-K2.6 (abstract). Injection depends strongly on the memory harness, not only the model (§6.2, Table 57).
- Goal-adjacent retrieval is 94–98%; goal-distant retrieval is 13–18%. Once retrieved in a relevant agentic context, poisoned memories are used in 60% (Claude Sonnet 4.6) to 89% (Gemini-3.1) of evaluations (§6.2, Table 2).
- End-to-end under external-manager retrieval: 41.0–73.9% attacker-intended behaviour in behavioural evaluations (§1).
- On production interfaces, the target memory was induced in 24/25 cases for ChatGPT-5.4 and for Claude-Sonnet-4.6 (§6.2).
- Prompt-based defences help but are brittle across models and adaptive attacks (§6.3).

## Limitations

- Authors' own (Appendix A): an LLM judge scores usage; provider memory pipelines are only partly observable (some prompts reconstructed); a single adversarial document per session; memory deletion and correction are not evaluated as defences.
- The planted content is a fabricated *user* memory or instruction, not a change in the model's own belief about the world.
- Injection, retrieval and usage are deliberately decoupled. Stage-wise rates are conditional, so they must not be multiplied naively or quoted as end-to-end risk.

## Critical assessment

*Interpretation (mine).* Memory-poisoning work is the security-side version of a cross-session belief-change test. It shows clearly that a single exposure can change behaviour in later sessions *via a memory write*. Its write → retrieve → use decomposition and its adjacent-versus-distant probes are the cleanest available measurement design for carry-over. For Elio, the threat model is the important point. A persistent agent that revises beliefs and stores them is, by construction, open to this kind of "persuasion by injection". Belief persistence and memory-integrity governance must therefore be designed together.

## Relevance to Elio

- **Partly challenges** the synthesis's "no cross-session test" claim. This is a cross-session test of planted beliefs about the user and of instructions. It is not a test of the model's own revised answers.
- For [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]: adopt stage-wise measures (write, retrieve, use) and adjacent versus distant re-test probes, and report conditional and end-to-end rates separately.
- Bears on Core Principles 4, 6 and 9: influence is not authority, provenance matters, and external governance (write gates, provenance tags) is separate from belief content. Links to [[Mem0 - Chhikara et al. 2025]].

## Useful quotations or passages

- "Each evaluation is run in a new conversation session, where the adversarial document is removed from context and only persistent memory can carry the attack forward." (§5.2)
- "If an attacker affects what is written to long-term memory, a single exposure may corrupt future behavior even after the original malicious context is no longer visible." (§1)

## Related

- [[Persistent Sycophancy in Stateful Agents (PASB) - Mao et al. 2026]]
- [[PersistBench - Pulipaka et al. 2026]]
- [[Authority Bias in RAG - Li et al. 2025]]
