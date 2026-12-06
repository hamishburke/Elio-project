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

## Research question
Do large language models have genuine awareness of their own internal states, or do their self-reports merely confabulate? Can a causal link be established between internal states and self-report?

## Method
"Concept injection": the authors inject activation patterns encoding known concepts directly into a model's residual stream (an application of activation steering) and measure whether the model notices and correctly identifies them. They also test recall of prior internal representations versus raw text inputs, whether models can distinguish their own outputs from artificial prefills, and whether they can modulate activations on request.

## Main findings
- Models can, in certain scenarios, notice injected concepts and accurately identify them, indicating a limited *functional* introspective awareness.
- Models show some ability to recall prior internal representations and distinguish them from text input, and some can use recalled intentions to tell their own outputs from prefills.
- Claude Opus 4 and 4.1 generally showed the greatest introspective awareness, but trends across models are "complex and sensitive to post-training strategies".
- Models can modulate internal representations when instructed or incentivised to "think about" a concept.
- The capacity is "highly unreliable and context-dependent"; introspection failures remain the norm.

## Limitations
Concept injection is "an unnatural setting" unlike training or deployment, so generalisation is unclear. The authors do not pin down a mechanistic explanation and note it could be shallow/narrowly specialised. They explicitly do not address human-like self-awareness or subjective experience, and warn introspective abilities "may not have the same philosophical significance they do in humans." Additional self-reported details may be confabulated.

## Critical assessment
*Interpretation.* This is the strongest causal evidence to date that some self-model of internal state exists and can be queried - but "functional awareness of internal states" is far weaker than a persistent self. The finding that introspective ability is post-training-sensitive matters for Elio: it suggests self-modelling is tunable, hence an engineering variable rather than a fixed property.

## Relevance to Elio
Elio needs a model that can report on its own state and distinguish genuine internal signal from narrative. Lindsey's method is a template for testing whether Elio's self-reports are grounded, and the finding that introspection is unreliable warns against trusting a persistent agent's self-narration without such causal probes.

## Useful quotations or passages
- "...models can, in certain scenarios, notice the presence of injected concepts and accurately identify them."
- "Our results indicate that current language models possess some functional awareness of their own internal states."
- "...this capacity is highly unreliable and context-dependent."

## Related
- [[Character Training - Anthropic 2024]]
- [[Looking Inward - Binder et al. 2024]]
- [[AI Welfare - Long et al. 2024]]
