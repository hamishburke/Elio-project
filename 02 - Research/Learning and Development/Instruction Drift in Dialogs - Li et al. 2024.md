---
title: "Instruction Drift in Dialogs - Li et al. 2024"
type: literature
status: investigating
created: "2026-12-10"
updated: "2026-12-10"
authors: [Kenneth Li, Tianle Liu, Naomi Bashkansky, David Bau, Fernanda Viégas, Hanspeter Pfister, Martin Wattenberg]
year: 2024
doi:
url: https://arxiv.org/abs/2402.10962
tags: [order-effects, persona-drift, frame-persistence, attention, path-dependence]
related:
  - "[[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]]"
  - "[[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]"
---

# Instruction Drift in Dialogs - Li et al. 2024

## Citation

Li, K., Liu, T., Bashkansky, N., Bau, D., Viégas, F., Pfister, H., & Wattenberg, M. (2024). *Measuring and Controlling Instruction (In)Stability in Language Model Dialogs.* Conference on Language Modeling (COLM 2024). arXiv:2402.10962. https://arxiv.org/abs/2402.10962. Code and data: https://github.com/likenneth/persona_drift.

Accessed: 2026-12-10. Version read: arXiv v4 HTML (2024-07-25), via a summarising fetch. Earlier versions were titled "Measuring and Controlling Persona Drift in Language Model Dialogs". COLM 2024 is stated in the arXiv comment field; the proceedings version was not read.

## Research question

Do chat models keep following an initial system prompt (persona, frame) over a multi-turn dialogue, or does its influence decay?

## Method

- **Self-chat protocol (§3):** two instances of a model converse, a simulated user with its own system prompt and an agent with the system prompt under test. Eight rounds; each round the user asks a probe question and a deterministic Python function scores the agent's adherence from 0 to 1.
- **Benchmark (§3.3):** 100 system prompts in 5 categories; drift results averaged over 200 random prompt pairs.
- **Models:** LLaMA2-chat-70B (main), gpt-3.5-turbo-16k (Appendix D), LLaMA2-7B for attention analysis.
- **Mitigation (§6):** split-softmax, a training-free rescaling of attention towards system-prompt tokens, compared with system-prompt repetition and classifier-free guidance.

## Main findings

- Significant instruction drift within eight rounds: the agent gradually stops following its own system prompt and starts adopting the user model's persona (abstract; Fig. 3A). An empty user prompt rules out the user prompt as the sole cause (Fig. 3B).
- Attention to system-prompt tokens falls sharply between turns (Fig. 4). The authors explain this with a geometric argument about token embeddings in a low-dimensional cone (§5, Appendix A).
- gpt-3.5-turbo-16k drifts less but still loses about 10% stability (Appendix D). RLHF partly helps (Appendix C).
- Split-softmax gives a better stability–performance trade-off than the baselines; classifier-free guidance helps only early, repetition helps later but uses context (§6.3–6.4, Figs. 5–6).

## Limitations

- Main results on one open model (LLaMA2-chat-70B), now dated; stability measured by simple scripted probes.
- Method comparison uses a small subset (one prompt per category, 20 ordered pairs; §6.4).
- The cone model is idealised (§7).

## Critical assessment

*Interpretation (mine).* This is counter-evidence to a naive "first frame wins" view of path dependence. In multi-turn context, an early frame's *direct* influence decays, and later material, including another agent's frame, takes over. If an early exposure has durable effects, they will more likely travel through what the agent *wrote* under that frame (and later re-reads) than through attention to the original text. This fits [[Sequential Anchoring in Decisions (BiasBuster) - Echterhoff et al. 2024]], where the agent's own earlier decisions do the anchoring.

## Relevance to Elio

- [[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]]: measure at several delays (immediately after the second text, after unrelated turns, in a fresh session with only memory) because in-context effects may decay or invert. Do not assume primacy.
- Relevant to Elio's identity and values architecture. Identity held only in a system prompt is subject to drift, a known engineering reason to keep values and identity in explicit, re-read state.

## Useful quotations or passages

- "we reveal a significant instruction drift within eight rounds of conversations" (abstract).
- "split-softmax presents a better trade-off between performance drop and instruction stability" (§6.4).

## Related

- [[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]
- [[02 - Research/Cognitive Autonomy/Accumulating Context Changes Beliefs - Geng et al. 2025]]
