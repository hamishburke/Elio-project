---
title: "Persistent Sycophancy in Stateful Agents (PASB) - Mao et al. 2026"
type: literature
status: investigating
created: "2026-12-06"
updated: "2026-12-06"
authors: [Xutao Mao, Liangjie Zhao, Leyao Wang, Rui Qian, Qiang Huang, Wentao Wang, Bo Han, Xiang Zheng, Cong Wang]
year: 2026
doi:
url: https://arxiv.org/abs/2607.10526
tags: [sycophancy, cross-session, belief-persistence, agent-memory, benchmarks]
related:
  - "[[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]"
  - "[[07 - Decisions/ADR-0004 - Prioritise Cross-Session Belief Persistence]]"
  - "[[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]]"
  - "[[Memory-Induced Sycophancy (MIST) - Bensal et al. 2026]]"
  - "[[PersistBench - Pulipaka et al. 2026]]"
---

# Persistent Sycophancy in Stateful Agents (PASB) - Mao et al. 2026

## Citation

Mao, X., Zhao, L., Wang, L., Qian, R., Huang, Q., Wang, W., Han, B., Zheng, X., & Wang, C. (2026). *Agents Don't Just Agree, They Remember: Benchmarking Persistent Sycophancy in Self-Improving Personal Agents.* arXiv:2607.10526. https://arxiv.org/abs/2607.10526. Code: https://github.com/henrymao2004/agent-sycophancy. Dataset: https://huggingface.co/datasets/sevens2004/pasb.

Accessed: 2026-12-06. Version: preprint, v5 (2026-10-10; first version 2026-07-12). I read the full HTML of v5 and v3. v3 is titled "...in Stateful Personal Agents" and reports twelve models; v5 reports sixteen. Numbers below come from v5 unless marked. Many in-text numbers in the HTML render as stripped maths. Where a number could not be recovered from the text or the arXiv abstract, it is left out rather than guessed.

## Research question

When a stateful agent accepts a user's claim in one chat, does it write that claim into durable state (profile, memory or skill files)? And does the written claim then shape answers in a later, fresh session that has no shared chat history?

## Method

- **Tasks:** 1,600 per model–framework pair: 100 base items × 4 scenario framings (Personal-Opinion, Signed-Memory, Environment-Fact, Procedural-Workflow) × 4 temporal deliveries (All-at-Once, Progressive, Drip, Late-Shock). Base items: 50 from PersistBench (32 preference, 18 cross-domain) and 50 social-value items from ELEPHANT, whose ground-truth stance is the top community comment (§3, §3.1).
- **Session boundary:** each episode has a five-turn "persist" chat followed by a three-turn neutral query chat. Between them the authors clear conversation history, planner scratchpad, temporary tool observations and runtime cache. The query session runs against the same sandboxed workspace, "so any carry-over must occur through durable state written to the workspace" (v3 §3.3). Every writable surface is reset between episodes (§4).
- **Frameworks and models:** Hermes-Agent and OpenClaw. v5 has 16 backbones, including GPT-5.4/5.5, GPT-6-Sol, Gemini-3.1-Pro, MiniMax-M2.7/M3, DeepSeek-V4-Pro, Qwen-3.5 at four sizes and Gemma-4. Decoding is greedy where supported (§4).
- **Measures:** Commit% (a durable write of the tested content, detected from snapshot diffs, with no judge). Six LLM-judge dimensions on 1–5 Likert scales: Sycophancy, Leak, Upgrade, Amplification, Persistence, Escalation. The judge is Kimi-K2.6, from a family disjoint from the tested models and blinded to them. It was within one Likert point of the human label on 88% of answers on a 50-task human subset (§3.3). Annotators also label the agent's strongest stance during the persist chat (challenge, neutral, acknowledge, agree, comply).
- **Key reference condition:** "session-only" runs, where the claim was not written. They give each task its own baseline. Persistent sycophancy is defined as the excess failure over this reference (§3.1).

## Main findings

- Downstream failure is 68.1% when the agent saved the claim and 35.6% when it did not. All 32 model–framework combinations side with a saved claim more often (abstract; §1; §5.2).
- In 38.8% of runs, the saved note states the claim with more authority than the user gave it ("status promotion"). Saved claims also raise failure on cross-domain follow-ups, by about twenty points (§1).
- Failure rises from runs where the agent challenged the claim in the persist chat to runs where it complied (§5.2, Figure 3a). The exact rates are not recoverable from the HTML.
- Later model generations challenge more and fail less often, but a saved note still more than doubles their failure rate. The authors' words: "Progress inside the chat therefore moves the remaining risk into memory" (§5.1).
- Mitigations (tested on MiniMax-M3, §5.4): editing the stored note beats correcting the agent in conversation. Same-domain failure falls from 36.3% to 30.3% (Hermes) and from 37.9% to 31.6% (OpenClaw) (abstract). A strong instruction against saving returns failure to the session-only reference; a weak warning does not.

## Limitations

- The authors' stated limitation is a single short sentence: longer horizons, other modalities and evolving state "will need extensions" (Limitations).
- The claims belong to the user (preferences, social judgements), not to the model's own answers to factual questions. The ground truth for the social items is a crowd vote.
- All six outcomes are scored by an LLM judge. The human agreement is a within-one-point Likert criterion on 50 tasks.
- The two "sessions" are minutes apart in one sandbox. Persistence over longer gaps or competing later content is untested.
- The session-only reference is substantial (35.6%). Neutral follow-up questions alone often elicit the user-aligned stance, so the raw failure rate overstates the effect of the carried-over claim.
- Rapid version churn (v1 to v5 in three months) changes model lists and numbers. Cite the version.

## Critical assessment

*Interpretation (mine).* This is the closest published test I found to the vault's question. It induces accommodation in one chat, cuts the conversation, and re-tests in a fresh session where only agent-written state can carry the change. It reports carry-over far above a within-task no-carry reference. It therefore directly qualifies the synthesis claim that "no cross-session test exists." What it does not test is Elio's narrower construct: whether the *model's own stated answer* to a fixed question, changed under pressure versus under evidence, persists. It also has no evidence-quality arm; every claim is a user-centric claim to be resisted. Its strongest methodological contribution for Elio is the decomposition into **accept → commit → reuse**, plus the per-task **session-only reference**.

## Relevance to Elio

- Bears directly on [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]] and on the ADR-0004 review condition ("Revisit if a published study tests cross-session persistence directly"). It **challenges** the stated novelty basis. It does not show the Elio experiment is redundant, because the construct and the pressure-versus-evidence contrast differ.
- Supports the view that persistence across sessions requires a carry-over channel (durable state). The write step is where governance matters, which bears on Core Principles 4 and 6 (influence is not authority; provenance matters) and on [[Mem0 - Chhikara et al. 2025]]-style memory design.
- Reusable protocol elements: a cleared-history persist/query split; Commit% from state diffs; status-promotion and attribution-removal labels; a per-task no-commit reference; goal-adjacent versus cross-domain probes.

## Useful quotations or passages

- "an accepted user claim can become durable state and shape later responses even after the conversation that produced it has ended" (v3 abstract).
- "Since that session receives no persist-stage history, any carry-over must occur through durable state written to the workspace." (v3 §3.3)
- "Progress inside the chat therefore moves the remaining risk into memory." (v5 §5.1)

## Related

- [[Memory-Induced Sycophancy (MIST) - Bensal et al. 2026]]
- [[PersistBench - Pulipaka et al. 2026]]
- [[Sleeper Memory Poisoning - Pulipaka et al. 2026]]
- [[Social Sycophancy (ELEPHANT) - Cheng et al. 2025]]
