---
title: "Reflexion - Shinn et al. 2023"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Noah Shinn, Federico Cassano, Edward Berman, Ashwin Gopinath, Karthik Narasimhan, Shunyu Yao]
year: 2023
doi: 10.48550/arXiv.2303.11366
url: https://arxiv.org/abs/2303.11366
tags: [autonomous-agents, llm-agents, self-reflection, verbal-reinforcement, episodic-memory]
related: []
---

# Reflexion - Shinn et al. 2023

## Citation
Shinn, N., Cassano, F., Berman, E., Gopinath, A., Narasimhan, K., & Yao, S. (2023). *Reflexion: Language Agents with Verbal Reinforcement Learning.* arXiv:2303.11366 [cs.AI]; published at NeurIPS 2023. https://arxiv.org/abs/2303.11366. Accessed: 2026-12-06.

## Research question
Can language agents improve across trials by learning from feedback through language alone - i.e. without updating model weights or expensive fine-tuning - instead of conventional reinforcement learning?

## Method
Reflexion reinforces agents "not by updating weights, but instead through linguistic feedback." After a trial, the agent converts a scalar or free-form feedback signal (external or internally simulated) into a verbal self-reflection, stores it in an episodic memory buffer, and conditions the next attempt on that text. Three feedback sources are explored: binary environment feedback, hand-written heuristics, and self-evaluation (LLM binary classification for decision-making; self-written unit tests for code). Evaluated on decision-making (ALFWorld), reasoning (HotPotQA), and programming (HumanEval, MBPP, plus LeetcodeHardGym). Ablations vary feedback type, incorporation method, and agent type.

## Main findings
Reported absolute gains of ~22% on ALFWorld over strong baselines within 12 iterative steps, ~20% on HotPotQA, and up to 11% on HumanEval Python (91% pass@1 vs GPT-4's 80%). Ablations show both components matter: removing self-reflection returns Rust HumanEval performance to baseline, and removing test generation drops it below baseline. The authors also report false-positive rates of self-written tests (16.3% on MBPP Python vs 1.4% on HumanEval Python), which inflate apparent accuracy.

## Limitations
The approach has "no formal guarantee for success" and depends on the LLM's own self-evaluation (or heuristics) for credit assignment. Self-generated tests can produce false positives and false negatives that mislead reflection. Gains vary by task and can be modest or negative (MBPP Python dropped from 0.80 to 0.77). Feedback must be observable and reasonably attributable.

## Critical assessment
*Interpretation.* Reflexion is the minimal, influential demonstration that a text memory of failures is a usable "semantic gradient." Its honesty about false-positive self-tests is notable. The design is episodic: reflections are scoped to a task and buffer, not to a persistent identity that survives across unrelated goals - so it is closer to per-task credit assignment than to the durable, self-directed memory Elio explores. Results are also tightly coupled to the base model's competence at self-critique.

## Relevance to Elio
Reflexion supplies the core mechanism Elio would need for belief revision and learning from its own errors - reflect, store, retry - but stops short of continuity: memory is episodic and task-bound. Elio extends this by asking what happens when reflective memory persists indefinitely and shapes future self-initiated goals, not just the next attempt at a fixed task.

## Useful quotations or passages
- "We propose Reflexion, a novel framework to reinforce language agents not by updating weights, but instead through linguistic feedback." (Abstract).
- "Reflexion agents verbally reflect on task feedback signals, then maintain their own reflective text in an episodic memory buffer to induce better decision-making in subsequent trials." (Abstract).

## Related
- [[Voyager - Wang et al. 2023]]
