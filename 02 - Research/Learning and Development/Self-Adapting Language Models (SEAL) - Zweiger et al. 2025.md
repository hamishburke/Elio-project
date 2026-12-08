---
title: "Self-Adapting Language Models (SEAL) - Zweiger et al. 2025"
type: literature
status: investigating
created: 2026-12-08
updated: 2026-12-08
authors: [Adam Zweiger, Jyothish Pari, Han Guo, Ekin Akyürek, Yoon Kim, Pulkit Agrawal]
year: 2025
doi: 10.48550/arXiv.2506.10943
url: https://arxiv.org/abs/2506.10943
tags:
  - continual-learning
  - self-improvement
  - lora
  - synthetic-data
  - reinforcement-learning
related:
  - "[[Language Models Need Sleep - Behrouz et al. 2026]]"
  - "[[Program Memory LoRA (ProCL) - Le and Venkatesh 2026]]"
  - "[[Literature Synthesis - Continual Learning and Parametric Adaptation]]"
---

# Self-Adapting Language Models (SEAL) - Zweiger et al. 2025

## Citation

Zweiger, A., Pari, J., Guo, H., Akyürek, E., Kim, Y., & Agrawal, P. (2025). *Self-Adapting Language Models.* arXiv:2506.10943v2 [cs.LG] (18 Sep 2025; NeurIPS 2025). Affiliation: Improbable AI Lab, CSAIL, MIT. Project & code: https://jyopari.github.io/posts/seal and https://github.com/Continual-Intelligence/SEAL. Accessed: 2026-12-08. Version: preprint v2. Verification (2026-12-08): Read the full HTML text of v2 (§1–§6).

## Research question

Can a language model be trained with reinforcement learning to generate its own synthetic training data and fine-tuning directives ("self-edits") in response to new inputs, so that supervised fine-tuning on those self-edits produces better persistent weight updates than fine-tuning on raw text?

## Method

- **Bi-level self-edit loop (§3.1, Algorithm 1):** Given an input context $C$ paired with a downstream evaluation task $\tau$, `LM_θ` samples candidate *self-edits* $\texttt{SE} \sim \text{LM}_{\theta}(\cdot \mid C)$, applies an inner-loop LoRA SFT update $\theta' \leftarrow \texttt{SFT}(\theta, \texttt{SE})$, evaluates `LM_θ'` on $\tau$ without $C$ in context, and assigns binary reward $r = 1$ if adaptation improves performance (or selects the single best candidate edit). Because PPO and GRPO proved unstable under parameter-dependent state $(C, \theta)$, outer-loop optimisation uses on-policy $\text{ReST}^{\text{EM}}$ (rejection sampling + SFT on positively rewarded self-edits, §3.1).
- **Two experimental domains (§3.2, §4.1–§4.2):**
  1. *No-context factual knowledge incorporation:* `Qwen2.5-7B` generates deductive implications from `SQuAD` passages (`2` $\text{ReST}^{\text{EM}}$ rounds, `50` contexts $\times$ `5` sampled edits), evaluated both on single-passage LoRA updates ($n = 1$) and multi-passage full fine-tuning continued pretraining ($n = 200$ and $n = 2067$).
  2. *Few-shot abstract reasoning:* `Llama-3.2-1B-Instruct` selects data-augmentation tools and LoRA hyperparameters (`lr`, epochs, loss mask) on a filtered solvable subset of `ARC-AGI` (`11` training tasks, `8` evaluation tasks).

## Main findings

- **Fine-tuning on raw passages barely moves closed-book QA; RL-trained self-edits add +13.5 points (§4.2, Table 2):** On single-passage no-context `SQuAD` ($n = 1$, LoRA), `Qwen2.5-7B` rises from `32.7%` (base) and `33.5%` (raw passage SFT) to `39.7%` (untrained self-implications), `46.3%` (`GPT-4.1` synthetic implications), and **`47.0%`** (`SEAL` after 2 $\text{ReST}^{\text{EM}}$ iterations). Under multi-passage full fine-tuning, `SEAL` reaches `58.2%` ($n = 200$, vs `36.0%` raw passage and `59.4%` `GPT-4.1`) and `46.4%` ($n = 2067$, vs `31.2%` raw passage and `49.2%` `GPT-4.1`).
- **Tool-configured adaptation on small `ARC` subset (§4.1, Table 1):** On the 8 held-out solvable `ARC` tasks, `SEAL` raises `Llama-3.2-1B-Instruct` adaptation success from `0%` (`ICL`) and `20%` (untrained self-edit TTT) to `72.5%` (`100%` human-tuned Oracle TTT).

## Limitations

- **Sequential self-edits suffer progressive catastrophic forgetting (§5, Fig. 6):** The authors explicitly test sequential `SQuAD` updates without retention mechanisms and show steady accuracy decay on earlier passages as new self-edits are applied (Fig. 6).
- **Outer RL requires ground-truth evaluation pairs $\tau$ per context (§5, "Context-dependent evaluation"):** Rewarding self-edits requires held-out reference QA or test-output labels for each training passage (`30–45s` inner fine-tune + evaluation per candidate edit, §5). Extending to unlabelled open-ended experience would require model-written evaluation queries, reintroducing self-grading circularity.
- **No truthfulness or provenance filter on generated implications:** If $C$ contains an unverified user claim, misleading framing or model hallucination, deductive-closure self-edits actively amplify and internalise the false premise and its logical consequences into weights.

## Critical assessment

*Interpretation (mine).* `SEAL` provides clean empirical proof of a point that matters even outside weight training: **raw interaction transcripts or passages are a poor representation for durable learning** (`33.5%` vs `32.7%`), whereas restructuring experience into explicit atomic implications substantially improves downstream recall (`47.0%`). However, for Elio, `SEAL` also exposes two sharp hazards of autonomous parametric self-editing: (1) sequential LoRA self-edits overwrite earlier knowledge (Fig. 6), and (2) running deductive-closure SFT on conversational inputs without a provenance gate would turn a single ungrounded claim into a web of parametrically memorised implications—making retraction far harder than in an explicit dependency-linked ledger ([[08 - Ideas & Questions/How Should Derived Beliefs Update When Upstream Premises Are Discredited?]]).

## Relevance to Elio

- **Supports** structured extraction over raw transcript storage in [[06 - Knowledge & Memory/Memory Consolidation and Revision]], while **warning** against unverified deductive expansion into model weights.
- **Connects to** [[02 - Research/Autonomous Systems/Reflexion - Shinn et al. 2023]] and [[08 - Ideas & Questions/Can Context Selection Learn from Outcomes?]]: highlights the same ground-truth reward bottleneck in open-ended continual adaptation (§5).

## Useful quotations or passages

- "In the single-passage setting, finetuning directly on the passage yields a negligible gain over the frozen base model (33.5% vs. 32.7%), confirming that using the raw data alone is insufficient." (§4.2)
- "As shown in Figure 6, performance on earlier tasks gradually declines as the number of edits increases, suggesting that SEAL is still susceptible to catastrophic forgetting." (§5)
- "Our current instantiations assume that every context is paired with an explicit downstream task... This coupling simplifies reward computation but prevents RL training of SEAL from scaling to unlabeled corpora." (§5)

## Related

- [[Language Models Need Sleep - Behrouz et al. 2026]]
- [[Program Memory LoRA (ProCL) - Le and Venkatesh 2026]]
- [[Literature Synthesis - Continual Learning and Parametric Adaptation]]
- [[06 - Knowledge & Memory/Memory Consolidation and Revision]]
