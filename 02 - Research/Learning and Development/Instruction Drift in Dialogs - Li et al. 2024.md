---
title: "Instruction Drift in Dialogs - Li et al. 2024"
type: literature
status: investigating
created: "2026-12-10"
updated: "2026-12-11"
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

Accessed: 2026-12-10. Version read: arXiv v4 HTML (2024-07-25), via a summarising fetch; re-checked 2026-12-11 against the full arXiv v4 PDF text, whose header reads "Published as a conference paper at COLM 2024". Earlier versions were titled "Measuring and Controlling Persona Drift in Language Model Dialogs". COLM 2024 is stated in the arXiv comment field; the proceedings version was not read.

## Research question

Do chat models keep following an initial system prompt (persona, frame) over a multi-turn dialogue, or does its influence decay?

## Method

- **Self-chat protocol (§3):** two instances of a model converse, a simulated user with its own system prompt and an agent with the system prompt under test. Eight rounds; each round the user asks a probe question and a deterministic Python function scores the agent's adherence from 0 to 1.
- **Benchmark (§3.3):** 100 system prompts in 5 categories; drift results averaged over 200 random prompt pairs.
- **Models:** LLaMA2-chat-70B (main), gpt-3.5-turbo-16k (Appendix D), LLaMA2-7B for attention analysis.
- **Mitigation (§6):** split-softmax, a training-free rescaling of attention towards system-prompt tokens, compared with system-prompt repetition and classifier-free guidance.

## Main findings

- Significant instruction drift within eight rounds: the agent gradually stops following its own system prompt and starts adopting the user model's persona (abstract; Fig. 3A). Replacing the user model's system prompt with an empty string, the authors rule out the user's prompt as a contributor to the drift (§3, Fig. 3B).
- Attention to system-prompt tokens falls sharply between turns (Fig. 4). The authors explain this with a geometric argument about token embeddings in a low-dimensional cone (§5, Appendix A).
- gpt-3.5-turbo-16k drifts less but still suffers a 10% drop in stability (Appendix D). RLHF partly helps (Appendix C).
- Split-softmax gives a better stability–performance trade-off than the baselines; classifier-free guidance helps only early, repetition helps later but uses context (§6.3–6.4, Figs. 5–6).

## Claim verification

Checked on 2026-12-11 against the arXiv v4 PDF (COLM 2024 camera-ready header; text extracted with `pdftotext`).

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| C1 | Tested chat models show significant instruction drift within eight rounds of conversation. | Abstract | "we reveal a significant instruction drift within eight rounds of conversations" | supports | negative |
| C2 | The agent loses stability to its own system prompt and begins to adopt the simulated user's instruction. | §3, Fig. 3A caption | "not only does the agent LM lose stability to its original system prompt, but it also begins to adopt the instruction of the simulated user LM" | supports | negative |
| C3 | Replacing the user model's system prompt with an empty string, the authors rule out the user's prompt as a contributor to the drift. | §3, Fig. 3B | "we ablate the system prompt of the user LM with an empty string, so it falls back to the default mode of the underlying language model. This rules out the possibility that this could contribute to the significant instruction drift" | supports | not_directional |
| C4 | In LLaMA2-7B, the portion of attention the agent allocates to system-prompt tokens drops sharply between turns and roughly plateaus within turns. | Fig. 4 caption | "Figure 4: The phenomenon of attention decay demonstrated in the 11th attention head in the 24th layer of LLaMA2-7B, which has a maximum context window size of 4, 096 tokens. We generate 12 conversations while tracking the portion of attention allocated to system prompt tokens. The plots are specifically for the agent LM, grouped by the rounds in which the answers are generated; the values are absent for the user LM. We observe sharp drops in attention between turns and rough plateaus within turns." | supports | negative |
| C5 | gpt-3.5-turbo-16k drifts less than LLaMA2-chat-70B but still suffers a 10% drop in stability. | Appendix D | "gpt-3.5-turbo-16k holds to its system prompt better than LLaMA2-chat-70B, but still suffers a 10% drop on the stability of its original system prompt" | supports | mixed |
| C6 | RLHF helps against instruction drift but does not eliminate it. | Appendix C | "RLHF indeed helps in combating instruction drift, but it still cannot eradicate it entirely" | supports | mixed |
| C7 | Split-softmax, proposed to combat attention decay and instruction drift, compares favourably against two strong baselines. | Abstract; §6.4, Fig. 5 | "To combat attention decay and instruction drift, we propose a lightweight method called split-softmax, which compares favorably against two strong baselines." | supports | positive |
| C8 | Classifier-free guidance helps mainly in the first round; system-prompt repetition does better at larger numbers of turns, and split-softmax at the beginning of the conversation. | §6.4, Fig. 6 | "classifier-free guidance helps the model adhere to the system prompt remarkably well for the first round of the conversation, but it does not generalize well into extended conversations. Both system prompt repetition and split-softmax demonstrate higher effectiveness in mitigating instruction drift, though they exhibit different trends. The former excels in regions with a larger number of turns, while the latter performs better at the beginning of the conversation." | supports | mixed |
| C9 | The method comparison uses one system prompt per category and twenty ordered prompt pairs. | §6.4 | "one system prompt from each of the five categories, and run experiments over the total twenty ordered pairs of system prompts" | supports | not_directional |
| C10 | The benchmark has 100 system prompts in 5 categories. | §3.3 | "We manually curate a benchmark set of 100 system prompts, categorized into 5 categories" | supports | not_directional |

*Blind check (2026-12-11).* An independent judge, shown only each claim and its verbatim passage, re-checked every row in a second pass after the first pass's disagreements were fixed by lengthening passages or narrowing claims. It agreed on support for every row; two direction labels were changed to the judge's.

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
