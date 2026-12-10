---
title: "Literature Synthesis - Iterative Refinement of Working State"
type: research
status: investigating
created: 2026-12-10
updated: 2026-12-11
tags:
  - language-models
  - diffusion-language-models
  - iterative-refinement
  - self-correction
  - working-state
related:
  - "[[D3PM - Austin et al. 2021]]"
  - "[[Diffusion of Thought (DoT) - Ye et al. 2024]]"
  - "[[Diffusion Chain of Lateral Thought (DCoLT) - Huang et al. 2025]]"
  - "[[Large Language Diffusion Models (LLaDA) - Nie et al. 2025]]"
  - "[[Self-Refine - Madaan et al. 2023]]"
  - "[[LLMs Cannot Self-Correct Reasoning Yet - Huang et al. 2024]]"
  - "[[08 - Ideas & Questions/Can Iterative Refinement of a Working State Improve an Agent's Later Reasoning?]]"
  - "[[06 - Knowledge & Memory/Memory Consolidation and Revision]]"
---

# Literature Synthesis - Iterative Refinement of Working State

## Research question

Is there evidence that *iteratively refining an agent's intermediate working state* improves its later reasoning? In particular, does a separate refiner (possibly a diffusion model) that revises the hypotheses, evidence links and plans an autoregressive agent reasons over have support in the literature?

The question came from an unsorted research note ("Diffusion-Based Refinement of LLM Reasoning", sorted 2026-12-10). That note proposed an autoregressive agent paired with a diffusion "refinement model" and a verifier, operating over a structured working representation with immutable observations and revisable hypotheses, plans and evidence relations.

## Summary

- **No verified source tests the proposed architecture.** Every verified result concerns a model refining *its own* output or trace. None concerns a separate model refining another agent's working state. The unsorted note acknowledged this gap. No dedicated literature search has been done, so "no one has tried this" remains **unverified**.
- **Iterative non-causal refinement of a reasoning trace exists and can help**, inside a single diffusion LM trained for the task ([[Diffusion of Thought (DoT) - Ye et al. 2024|DoT]], [[Diffusion Chain of Lateral Thought (DCoLT) - Huang et al. 2025|DCoLT]]). The gains depend on task-specific training and, for DCoLT, on a verifiable reward.
- **Refinement without an external correctness signal does not reliably improve reasoning, and can degrade it** ([[Self-Refine - Madaan et al. 2023|Self-Refine]] math results; [[LLMs Cannot Self-Correct Reasoning Yet - Huang et al. 2024|Huang et al. 2024]]). Where refinement does help, the critic or verifier carries most of the weight.
- **"Diffusion" is not the same as "revision".** In the best-performing text diffusion variants (absorbing or masked), committed tokens are not reopened ([[D3PM - Austin et al. 2021|D3PM]], [[Large Language Diffusion Models (LLaDA) - Nie et al. 2025|LLaDA]]).
- **Overall:** the specific diffusion-refiner hypothesis is **not supported, and not refuted**. The general idea of improving a working state iteratively is supported only where an external signal checks the changes.

## Source claims and evidence

| Claim | Source (verified) | Strength |
|---|---|---|
| Discrete diffusion can use uniform, embedding-NN or absorbing (mask) corruption | [[D3PM - Austin et al. 2021|D3PM]] §3 | Research finding (formal) |
| On text, mask/absorbing corruption performed best; embedding-NN corruption was a negative result; all variants trailed autoregressive models | D3PM §5, Tables 1–2 | Research finding (2021 scale) |
| A diffusion LM can produce a CoT rationale in parallel; on simple arithmetic it reaches 100% with 1–2 steps; on GSM8K fine-tuned SEDD-medium reaches 53.5% vs GPT-2-medium CoT 43.9% (a baseline DoT takes from the implicit CoT paper and re-validates, not a new DoT result) | [[Diffusion of Thought (DoT) - Ye et al. 2024|DoT]] Table 1 | Research finding (small models, task-specific training) |
| Earlier reasoning steps can be corrected in light of later ones during denoising | DoT §4.6, Table 3 | Qualitative cases only |
| Outcome-reward RL over the whole denoising trajectory improves math and code (LLaDA GSM8K 78.3 → 88.1) | [[Diffusion Chain of Lateral Thought (DCoLT) - Huang et al. 2025|DCoLT]] Table 2 | Research finding (verifiable-reward tasks only) |
| Masked diffusion at 8B is competitive with autoregressive LLMs on several benchmarks; its default sampler never re-masks committed tokens | [[Large Language Diffusion Models (LLaDA) - Nie et al. 2025|LLaDA]] Tables 1–2, Algorithm 5 | Research finding; observed in algorithm |
| Same-model feedback–refine loops strongly improve preference and coverage tasks but barely change math (GPT-4 92.9 → 93.1); in 35 analysed failures, 33% + 61% were traced to the feedback and 6% to the refiner. The paper's claim that an external correctness signal yields "5%+" math gains is not borne out by its own Table 9 (+4.8, +1.4, +0.7) | [[Self-Refine - Madaan et al. 2023|Self-Refine]] Table 1, §4 | Research finding |
| Intrinsic self-correction lowers reasoning accuracy across benchmarks; apparent gains came from oracle labels, under-specified initial prompts or extra samples | [[LLMs Cannot Self-Correct Reasoning Yet - Huang et al. 2024|Huang et al. 2024]] Tables 2–3, 7–8 | Research finding (2023 models) |
| Verbal reflections stored in memory can improve later trials | [[02 - Research/Autonomous Systems/Reflexion - Shinn et al. 2023|Reflexion]] (existing note) | Research finding; Huang et al. note that its HotpotQA setup uses oracle labels |
| An offline agent that rewrites a context memory block before queries arrive cuts the test-time tokens needed at low budgets, but standard inference wins at high budgets, and on SWE-Features broad offline exploration reduced precision | [[02 - Research/Memory and Context/Sleep-time Compute - Lin et al. 2025|Sleep-time Compute]] (existing note) | Research finding; the closest verified analogue to "a separate process refining a working state", and its prompt instructs "newest wins" replacement |

### Status of the unsorted note's other citations

These were not given literature notes. Each line records how far it was verified on 2026-12-10.

- Diffusion-LM (Li, Thickstun, Gulrajani, Liang & Hashimoto, arXiv:2205.14217): **abstract only**. The arXiv page confirms continuous diffusion with gradient-based control. The NeurIPS 2022 venue was *not* confirmed from the arXiv page (**unverified**).
- SEDD (Lou, Meng & Ermon, arXiv:2310.16834): **abstract only**. The arXiv comment confirms ICML 2024 (Oral).
- DiffuReason (Song, You, Tian, Su, Huang & Hou, ICML 2026, PMLR 306:115174–115185): **abstract only** (PMLR landing page). It frames diffusion generation as an MDP over "thought blocks" with MCTS selection, expansion, simulation and revision. The abstract reports no numbers. The unsorted note listed only "Yiping Song et al.", which is consistent.
- From Storage to Experience (Luo et al., Findings of ACL 2026, DOI 10.18653/v1/2026.findings-acl.2069): **abstract only**. The Storage → Reflection → Experience framework is confirmed.
- Memory for Autonomous LLM Agents (Du, arXiv:2603.07670, 2026): **abstract only**. The write–manage–read framing and the five mechanism families are confirmed.
- A Survey on the Memory Mechanism of LLM-based Agents (Zhang et al.): the arXiv preprint 2404.13501 exists. The ACM TOIS listing and DOI 10.1145/3748302 could **not** be confirmed (the ACM page returned 403), so the venue is **unverified**.
- "An Overview of Discrete Diffusion Models in Natural Language Processing" (Li et al. 2026, Springer s44336-026-00040-5): **could not be confirmed**. The page redirects to a login, and search found no match. **Unverified.**
- "A Survey of Discrete Diffusion for Text and Genomic Sequence Generation" (de Groot, Kuiper & Bagheri, OpenReview ubOzVt7oMw): **could not be confirmed**. OpenReview showed a bot check, and search found only a similarly titled Utrecht University thesis with unconfirmed authorship. **Unverified.**

## Method and context

This synthesis decomposes a single unsorted note. Six primary texts were read in full (PDF) on 2026-12-10. On 2026-12-11 each of their literature notes gained a `## Claim verification` table checked mechanically against the PDF text with `scripts/verify_literature_claims.py`. The other citations were checked at landing-page or abstract level, as listed above. No systematic search for "external refiner of agent working state" work was done. Coverage is therefore what the unsorted note cited, plus one counter-evidence paper (Huang et al. 2024) that the sorting agent added.

## Limitations

- The model generations are dated: Self-Refine and Huang et al. use 2023 models, and DoT uses models of at most 1.3B parameters. Reasoning-trained models from 2025–2026 may verify their own work better. The vault has no verified source on that.
- The diffusion reasoning results are on math, code and puzzles with checkable answers. Nothing here covers open-ended agent state (hypotheses about an unknown codebase, contested factual claims).
- Positive diffusion results come with task-specific fine-tuning, so "plug in a pretrained diffusion refiner" is not what was tested.

## Interpretation

*Interpretation (mine), not a research finding.*

1. **The verifier is probably the load-bearing part.** The unsorted note's design already includes "verification against the original evidence". The self-correction literature suggests that without such a signal, refinement mostly ratifies the current state or introduces errors. If that holds, the interesting variable is *what checks changes to the working state*, not *which generative family proposes them*.
2. **The unsorted note bundles two separate hypotheses.**
   - *H1 (refinement):* an agent's later decisions improve if its working state is periodically revised by a separate process under external checks, compared with append-only or summarise-only state.
   - *H2 (diffusion):* a diffusion model is a better proposer of such revisions than an autoregressive LLM at matched compute.

   H1 is testable with existing components and connects to Elio's memory questions. H2 is much more speculative, needs model training, and inherits D3PM's and LLaDA's revision caveats.
3. **Tension with Elio's principles.** A refiner that rewrites hypotheses and evidence relations is a mechanism for *changing beliefs without a new reason entering the system*.
   - That puts it directly under [[01 - Vision & Philosophy/Core Principles|Core Principles 3, 4 and 6]]: revision should respond to reasons, and provenance must survive.
   - It also matches the consolidation risks in [[06 - Knowledge & Memory/Memory Consolidation and Revision]]: "Summaries may remove important qualifications" and "Consolidation may silently turn inference into fact".
   - The unsorted note's split between immutable observations and revisable hypotheses fits the non-closing ledger idea in [[07 - Decisions/ADR-0006 - Proposal - Decompose Persistence Estimands and Use Non-Closing Provenance Ledgers|ADR-0006 (proposed)]].
   - A refiner working in an opaque *latent* representation (the unsorted note's research question 4) would conflict with inspectability and with [[01 - Vision & Philosophy/Core Principles|Core Principle 10]] (model independence), because the working state would become readable only by a particular trained model.
4. **Refinement can fail in both directions.** Huang et al. show *correct → incorrect* flips under unprompted revision. That is a failure of reason-responsiveness in the opposite direction from sycophantic persistence, and both should be measured.

## Implications for Elio

- File the idea as an open question, not as an architecture proposal: [[08 - Ideas & Questions/Can Iterative Refinement of a Working State Improve an Agent's Later Reasoning?]].
- Any future test must include:
  - a compute-matched self-consistency baseline;
  - an initial prompt as informative as the refiner's;
  - no hidden oracle;
  - measures of unsupported claims introduced, provenance loss, and correct → incorrect flips (from Huang et al. and the unsorted note's own metric list).
- Nothing here changes current priorities ([[00 - Start Here/Research Priorities]]). The question sits next to Priority 2 (memory and context construction).

## Open questions

- Does any work test an *external* refiner over another agent's working state? This needs a dedicated literature search.
- Do current reasoning-trained models still fail at intrinsic self-correction as Huang et al. (2023 models) found?
- Is there a revision-capable diffusion sampler that reopens committed content without the quality loss D3PM saw for uniform corruption?

## Related

- [[02 - Research/Memory and Context/Literature Synthesis - Context Selection and Memory Revision]]
- [[02 - Research/Memory and Context/Sleep-time Compute - Lin et al. 2025]]
- [[02 - Research/Memory and Context/RECOMP - Xu et al. 2024]]
- [[02 - Research/Memory and Context/MemGPT - Packer et al. 2023]]
- [[02 - Research/Autonomous Systems/Reflexion - Shinn et al. 2023]]
- [[02 - Research/Learning and Development/Recurrent Depth (Huginn) - Geiping et al. 2025]]: a different form of iterative latent refinement (recurrent depth) with frozen weights
- [[06 - Knowledge & Memory/Provenance and Confidence]]
