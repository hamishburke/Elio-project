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

**Verification (2026-12-06):** Checked against the full text of arXiv:2303.11366v4 (10 Oct 2023, PDF): Abstract, §1, §4.1-4.3, Tables 1-3, §5. All quantitative claims below confirmed; the false-positive figure is clarified (it is a conditional rate on one benchmark), and the feedback source per task is made explicit (HotPotQA used ground-truth exact-match grading, not self-evaluation). Not checked: appendix figures and the LeetcodeHardGym construction details; NeurIPS camera-ready not compared.

## Research question
Can language agents improve across trials by learning from feedback through language alone - i.e. without updating model weights or expensive fine-tuning - instead of conventional reinforcement learning?

## Method
Reflexion reinforces agents "not by updating weights, but instead through linguistic feedback." After a trial, the agent converts a scalar or free-form feedback signal (external or internally simulated) into a verbal self-reflection, stores it in an episodic memory buffer, and conditions the next attempt on that text. Three feedback sources are explored: binary environment feedback, hand-written heuristics, and self-evaluation (LLM binary classification for decision-making; self-written unit tests for code). Per task: ALFWorld used a hand-written heuristic or LLM classification to decide when to reflect (§4.1); HotPotQA used "exact match answer grading using the environment to give a binary success signal" - i.e. ground truth, not self-judgement (§4.2); programming used up to 6 self-generated unit tests, with final pass@1 scored on the benchmark's hidden tests (§4.3). Memory is a bounded sliding window: the last 3 reflections for ALFWorld/HotPotQA and 1 for programming (§4.1-4.3, §5). Evaluated on decision-making (ALFWorld), reasoning (HotPotQA), and programming (HumanEval, MBPP, plus LeetcodeHardGym). Ablations vary feedback type, incorporation method, and agent type.

## Main findings
Reported absolute gains of ~22% on ALFWorld over strong baselines within 12 iterative steps (130 of 134 tasks completed, §4.1), ~20% on HotPotQA (100 questions, §4.2), and up to 11% on HumanEval Python (91.0% pass@1 vs GPT-4's 80.1%, Table 1) (§1; confirmed). Ablations show both components matter: removing self-reflection returns Rust HumanEval performance to baseline (0.60), and removing test generation drops it below baseline (0.52 vs 0.60; full Reflexion 0.68) (Table 3, 50 hardest HumanEval-Rust problems; confirmed). The authors also report false-positive rates of self-written tests - defined as P(solution incorrect | all self-written tests pass) - of 16.3% on MBPP Python vs 1.4% on HumanEval Python (§4.3; Table 2 FP column gives 0.16 for MBPP Python and MBPP Rust, 0.13 HumanEval Rust, 0.01 HumanEval Python). They use this to explain why Reflexion underperformed GPT-4 on MBPP Python: a false positive makes the agent "prematurely report an invalid submission" (§4.3).

## Limitations
The approach relies on "the LLM's self-evaluation capabilities (or heuristics)" and on "not having a formal guarantee for success" (§1; the harvest's quotation was a paraphrase) and depends on the LLM's own self-evaluation (or heuristics) for credit assignment. Self-generated tests can produce false positives and false negatives that mislead reflection. Gains vary by task and can be modest or negative (MBPP Python dropped from 0.80 to 0.77, Table 2; 80.1 to 77.1 in Table 1). The authors limit long-term memory "to a sliding window with maximum capacity" (§5). Feedback must be observable and reasonably attributable.

## Critical assessment
*Interpretation.* Reflexion is the minimal, influential demonstration that a text memory of failures is a usable "semantic gradient." Its honesty about false-positive self-tests is notable. Note that self-evaluation is the soft spot only where the paper actually uses it (code tests, ALFWorld classification/heuristic); the HotPotQA results rest on ground-truth grading. The design is episodic: reflections are scoped to a task and buffer, not to a persistent identity that survives across unrelated goals - so it is closer to per-task credit assignment than to the durable, self-directed memory Elio explores. Results are also tightly coupled to the base model's competence at self-critique.

## Relevance to Elio
Reflexion supplies the core mechanism Elio would need for belief revision and learning from its own errors - reflect, store, retry - but stops short of continuity: memory is episodic and task-bound. Elio extends this by asking what happens when reflective memory persists indefinitely and shapes future self-initiated goals, not just the next attempt at a fixed task.

## Useful quotations or passages
- "We propose Reflexion, a novel framework to reinforce language agents not by updating weights, but instead through linguistic feedback." (Abstract; verified v4).
- "the false positive test execution rate for MBPP Python is 16.3% while the rate for HumanEval Python is a mere 1.4%" (§4.3).
- "Reflexion agents verbally reflect on task feedback signals, then maintain their own reflective text in an episodic memory buffer to induce better decision-making in subsequent trials." (Abstract; verified v4).

## Related
- [[Voyager - Wang et al. 2023]]
