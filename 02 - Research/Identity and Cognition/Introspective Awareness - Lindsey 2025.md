---
title: "Introspective Awareness - Lindsey 2025"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Jack Lindsey]
year: 2025
doi:
url: https://transformer-circuits.pub/2025/introspection/index.html
tags: [introspection, self-awareness, interpretability, activation-steering, self-model]
related: []
---

# Introspective Awareness - Lindsey 2025

## Citation
Lindsey, J. (2025). "Emergent Introspective Awareness in Large Language Models." Transformer Circuits Thread (Anthropic). Published 29 October 2025. https://transformer-circuits.pub/2025/introspection/index.html. Accessed: 2026-12-06. Note: the title in the task brief ("Emergent introspective awareness in LLMs") was corrected to the paper's actual title; author confirmed as Jack Lindsey (single author, Anthropic).

**Verification (2026-12-06):** Checked against the live HTML of the paper (fetched 2026-12-06; "Published October 29th, 2025"): Abstract, Introduction caveats, Quick Tour, Methods Notes, "Self-report of Injected Thoughts" (incl. Comparison Across Models), Overall trends. All quotations confirmed verbatim; quantitative success rates added below (the harvest note gave none). Not checked: the interactive figures' per-model numbers, the appendices, and the prefill and intentional-control sections in quantitative detail.

## Research question
Do large language models have genuine awareness of their own internal states, or do their self-reports merely confabulate? Can a causal link be established between internal states and self-report?

## Method
"Concept injection": the authors inject activation patterns encoding known concepts directly into a model's residual stream (an application of activation steering) and measure whether the model notices and correctly identifies them. No finetuning is involved; experiments use nine production Claude models (Opus 4.1 down to Haiku 3) plus unreleased "helpful-only" variants sharing the same base models (Methods Notes). They also test recall of prior internal representations versus raw text inputs, whether models can distinguish their own outputs from artificial prefills, and whether they can modulate activations on request.

## Main findings
- Models can, in certain scenarios, notice injected concepts and accurately identify them, indicating a limited *functional* introspective awareness. **Rates:** at the best layer (about two-thirds through the model) and injection strength, Opus 4.1 detects and identifies the injected concept on "about 20% of trials"; production models showed "0 false positives over 100 trials" on control trials, while some helpful-only variants "sometimes have a high rate of false positives". Without explaining the setup to the model, affirmative responses rose from 20% to 42% (of 50) but "only 2 out of 50 trials were suggestive of introspective awareness"; a prompt variant gave 18% (of 50) detection (Self-report of Injected "Thoughts").
- Models show some ability to recall prior internal representations and distinguish them from text input, and some can use recalled intentions to tell their own outputs from prefills.
- Claude Opus 4 and 4.1 generally showed the greatest introspective awareness, but trends across models are "complex and sensitive to post-training strategies" (Abstract). Some older production models were reluctant to take part in introspective exercises, while refusal-minimising variants performed better (Overall trends).
- Models can modulate internal representations when instructed or incentivised to "think about" a concept.
- The capacity is "highly unreliable and context-dependent"; introspection failures remain the norm.

## Limitations
Concept injection is "an unnatural setting" unlike training or deployment, so generalisation is unclear. The authors do not pin down a mechanistic explanation and note it could be shallow/narrowly specialised. They explicitly do not address human-like self-awareness or subjective experience, and warn introspective abilities "may not have the same philosophical significance they do in humans." Additional self-reported details may be confabulated.

## Critical assessment
*Interpretation.* This is the strongest causal evidence to date that some self-model of internal state exists and can be queried (though at roughly a 20% best-case hit rate, with zero false alarms for production models) - but "functional awareness of internal states" is far weaker than a persistent self. The finding that introspective ability is post-training-sensitive (not finetune-induced: Lindsey uses no task finetuning, unlike Binder et al.) matters for Elio: it suggests self-modelling is tunable, hence an engineering variable rather than a fixed property.

## Relevance to Elio
Elio needs a model that can report on its own state and distinguish genuine internal signal from narrative. Lindsey's method is a template for testing whether Elio's self-reports are grounded, and the finding that introspection is unreliable warns against trusting a persistent agent's self-narration without such causal probes.

## Useful quotations or passages
- "...models can, in certain scenarios, notice the presence of injected concepts and accurately identify them." (Abstract; verified)
- "Overall, our results indicate that current language models possess some functional awareness of their own internal states." (Abstract; verified)
- "at the optimal injection strength and layer, Opus 4.1 succeeds on about 20% of trials." (Self-report of Injected "Thoughts"; verified; the Quick Tour gives "about 20% of the time" for Opus 4.1 and 4)
- "...this capacity is highly unreliable and context-dependent." (Abstract; verified)

## Related
- [[Character Training - Anthropic 2024]]
- [[Looking Inward - Binder et al. 2024]]
- [[AI Welfare - Long et al. 2024]]
