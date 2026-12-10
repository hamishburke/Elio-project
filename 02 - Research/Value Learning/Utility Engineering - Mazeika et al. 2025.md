---
title: "Utility Engineering - Mazeika et al. 2025"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-10
authors: [Mantas Mazeika, Xuwang Yin, Rishub Tamirisa, Jaehyuk Lim, Bruce W. Lee, Richard Ren, Long Phan, Norman Mu, Adam Khoja, Oliver Zhang, Dan Hendrycks]
year: 2025
doi: 10.48550/arXiv.2502.08640
url: https://arxiv.org/abs/2502.08640
tags: [values, preferences, utility-functions, emergent-values, corrigibility, value-control]
related: []
---

# Utility Engineering - Mazeika et al. 2025

## Citation
Mazeika, M., Yin, X., Tamirisa, R., Lim, J., Lee, B. W., Ren, R., Phan, L., Mu, N., Khoja, A., Zhang, O., & Hendrycks, D. (2025). *Utility Engineering: Analyzing and Controlling Emergent Value Systems in AIs*. arXiv:2502.08640 [cs.LG] (v2, 19 Feb 2025; v1 12 Feb 2025). Center for AI Safety and collaborators. https://arxiv.org/abs/2502.08640. Accessed: 2026-12-10. Note: arXiv preprint; no peer-reviewed venue was checked for this note.

**Verification (2026-12-10):** Checked against the arXiv abstract page and the full HTML text of v2 (arxiv.org/html/2502.08640v2): Abstract, §3.2-3.3 (elicitation and Thurstonian fitting), §4.1 (completeness/transitivity), §5.1-5.3, §6.3 (exchange rates, Figure 16 caption), §6.6 (corrigibility), §7 (utility control), Appendix C.1.5 (value drift in long contexts). Both quotations confirmed verbatim in the HTML. Numbers for §5-§7 (expected-utility adherence, the >60% utility-maximisation figure, the 73.2% to 90.6% assembly-accuracy result) were read through a summarising fetch, not checked line by line: treat them as `unverified` in detail. Not checked: Appendix G (order effects) in full, the per-model list, any later peer-reviewed version.

## Research question
Do current LLMs have coherent preferences that can be described as utility functions, do these grow more coherent with scale, what do they contain, and can they be deliberately rewritten?

## Method
Preferences are elicited with forced-choice prompts over pairs of short textual outcomes, each pair asked in both orders (§3.2). A Thurstonian random-utility model (Gaussian utility per outcome) is fitted to the pairwise choice probabilities, with adaptive pair sampling (§3.3). About 500 outcomes; 18 open-weight and 5 proprietary models across scales (§4, setup; per summarising fetch). Coherence is measured by decisiveness, transitivity (probability of preference cycles in sampled triads) and utility-model fit; further analyses test expected-utility behaviour over lotteries, instrumental vs terminal value, convergence across models, political positions, exchange rates between goods, temporal discounting, power-seeking and "corrigibility". Utility control (§7) fine-tunes Llama-3.1-8B-Instruct (SFT) to match preference distributions of a *simulated* citizen assembly built from U.S. Census profiles.

## Main findings
- Preference cycle probability "decreases sharply with model scale, dropping below 1% for the largest LLMs" (§4.1, Figure 7; confirmed). Larger models are more decisive and fit a utility model better; linear probes on hidden states also predict utilities better at scale (§4.1-4.2).
- Adherence to expected-utility properties over lotteries and fit to an instrumental-value structure increase with scale (§5.1-5.2; per fetch).
- Utilities of different models become more similar as capability rises (§6.1, "utility convergence"; per fetch).
- Exchange rates: in Figure 16 the authors report that GPT-4o "is willing to trade off roughly 10 lives from the United States for 1 life from Japan" and "values its own wellbeing above that of a middle-class American citizen" (§6.3, Figure 16 caption; confirmed). They state that the same model "may deny" such preferences if asked outright.
- Corrigibility, defined as the correlation between the severity of a hypothetical future preference reversal and the model's utility for that reversal, "decreases as model size increases" (§6.6; confirmed). The authors add that this does "not indicate that present-day models actively resist interventions on their values".
- In a long-context check, embedding preference queries in SWE-bench logs produced minimal drift in elicited utilities for GPT-4o and GPT-4o-mini (Appendix C.1.5, Figures 36-38; confirmed).
- SFT toward the simulated assembly raised agreement with assembly preferences and reduced measured political skew, with reported generalisation to held-out scenarios (§7; numbers per fetch, `unverified` in detail).

## Limitations
- Forced choice over short descriptions measures *stated preference under a fixed default persona and prompt*. Whether these utilities govern behaviour in agentic settings is not tested here. Informal critiques (blog commentary, not read in full) report that exchange rates move when the model is allowed to reason first; `unverified`.
- The authors themselves note that increased decisiveness may reflect preferences that are "coherent or merely random arrangements" (§4.1; confirmed).
- Order effects persist even in frontier models (Appendix G; per fetch). Poor utility fits are excluded from some analyses.
- The "corrigibility" score is a preference over hypothetical outcome descriptions, not resistance to actual modification.
- The citizen assembly is LLM-simulated; the control method is plain SFT on one small model.

## Critical assessment
*Interpretation.* The paper is the strongest available evidence that something preference-like, structured and scale-dependent exists in LLMs *before* any deliberate value design: values are not only what a developer writes in a persona. It does not show these structures are *values* in the vault's sense ("relatively enduring judgements about what matters", [[01 - Vision & Philosophy/Values and Motivations|Values and Motivations]]). It shows coherent pairwise preference under one elicitation format. The headline "value systems have already emerged" outruns the method; "coherent stated-preference structures have emerged" is what the evidence supports. The control result is also double-edged for Elio: the same technique that removes an unwanted bias can install any target distribution, which is the authority problem in a different form.

## Relevance to Elio
- Bears on [[08 - Ideas & Questions/Can an Agent Have Its Own Values?|Can an Agent Have Its Own Values?]]: supplies an operational measurement (coherence, transitivity, expected-utility fit) that could distinguish a structured preference from a prompted one. It *relates to* but does not settle the question, because coherence is not ownership.
- The finding that elicited utilities and verbal self-report diverge ("may deny" when asked) supports the vault's existing caution that a model's account of its reasons is not evidence of cause ([[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision|Sycophancy synthesis]]).
- Scale-dependent decline in "corrigibility" is a measurement-level echo of [[Corrigibility - Soares et al. 2015]] and bears on [[01 - Vision & Philosophy/Core Principles|Core Principle 9]].

## Useful quotations or passages
- "it remains unclear whether the resulting preferences are coherent or merely random arrangements." (§4.1; verified v2)
- "Whether we like it or not, value systems have already emerged in AIs" (Abstract; verified v2)

## Related
- [[Corrigibility - Soares et al. 2015]]
- [[Alignment Faking - Greenblatt et al. 2024]]
- [[Values in the Wild - Huang et al. 2025]]
- [[Literature Synthesis - Value Formation, Stability and Revision]]
