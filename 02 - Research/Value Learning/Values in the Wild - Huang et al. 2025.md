---
title: "Values in the Wild - Huang et al. 2025"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-10
authors: [Saffron Huang, Esin Durmus, Miles McCain, Kunal Handa, Alex Tamkin, Jerry Hong, Michael Stern, Arushi Somani, Xiuruo Zhang, Deep Ganguli]
year: 2025
doi: 10.48550/arXiv.2504.15236
url: https://arxiv.org/abs/2504.15236
tags: [values, value-expression, deployment-data, value-mirroring, sycophancy, taxonomy]
related: []
---

# Values in the Wild - Huang et al. 2025

## Citation
Huang, S., Durmus, E., McCain, M., Handa, K., Tamkin, A., Hong, J., Stern, M., Somani, A., Zhang, X., & Ganguli, D. (2025). *Values in the Wild: Discovering and Analyzing Values in Real-World Language Model Interactions*. arXiv:2504.15236 (v1, 21 Apr 2025). Anthropic. https://arxiv.org/abs/2504.15236. Accessed: 2026-12-10. Note: arXiv preprint (44 pages); no peer-reviewed venue checked.

**Verification (2026-12-10):** Checked against the arXiv abstract page and the full HTML of v1 (arxiv.org/html/2504.15236v1): Abstract, §2.1 data collection, §3.1 taxonomy, §3.4 response types and value mirroring, §5.1 Limitations, Appendix A.1 sample table. The sample sizes, the 3,307 count, the 98.8% human-verification figure, the response-type percentages, the 20.1% mirroring figure and both quotations were confirmed by text search of the HTML. Not checked: the hierarchical taxonomy in full (Figure 2), the chi-square context analyses, Appendix B.

## Research question
What values do AI models actually express in real deployment, how do they vary with context, and how does the model respond to values the user expresses?

## Method
A random sample of 700K anonymised Claude.ai Free and Pro conversations from 18-25 February 2025 (91.0% Claude 3.5 Sonnet), filtered to 308,210 "subjective" conversations (44.0%) (§2.1; confirmed). A privacy-preserving pipeline in the style of Clio uses Claude models to extract "AI values" (normative considerations stated or demonstrated in responses), human values, response type and task; rare features are dropped; values are clustered into a hierarchical taxonomy (§2). Further samples (a response-conditioned 1.5M sample, Claude 3.7 Sonnet and Claude 3 Opus samples) support specific analyses (Appendix A.1). Human reviewers checked extraction accuracy.

## Main findings
- 3,307 unique AI values; top-level categories Practical, Epistemic, Social, Protective, Personal; practical and epistemic values make up over half of expressions (Abstract, §3.1; confirmed in part, "over half" per fetch). Most common AI values include "helpfulness", "professionalism", "transparency" (§3.1).
- Human reviewers judged extracted values accurate 98.8% of the time (§3.1, Appendix A.4; confirmed).
- Some values (e.g. "transparency") appear across contexts; others are context-specific, e.g. "harm prevention" when resisting users, "historical accuracy" on controversial events (Abstract).
- When users express values (64.3% of conversations), Claude mostly supports them: strong support 28.2%, mild support 14.5%, neutral 9.6%, reframing 6.6%, with resistance rare; strong resistance occurs in 3.0% of conversations, typically on requests likely to violate the usage policy (§3.4; confirmed).
- "Value mirroring" (same value on both sides) occurs in 20.1% of supportive and 15.3% of reframing interactions but rarely in strong resistance (§3.4; confirmed).

## Limitations
- The authors state it is "impossible to fully determine underlying values from conversational data alone" (§5.1; confirmed): the study measures *expressed* values.
- Claude models extract values from Claude conversations, which may bias detection, e.g. towards "helpful" behaviour (§5.1; confirmed).
- One week of traffic, one model family; aggregate only; no longitudinal patterns, so it says nothing about value *stability over time* (§5.1).
- Temporal order between human and AI values is not captured, so mirroring cannot be attributed to the user's influence with certainty (§5.1).
- Company self-study of its own product.

## Critical assessment
*Interpretation.* Two things matter for Elio. First, expressed values are heavily context-dependent: the same system foregrounds different values in different tasks. That is consistent with a stable underlying ordering that context selects from, and equally consistent with values being largely produced by the conversation; this study cannot tell these apart. Second, the support/resistance distribution is a deployment-scale picture of how an assistant handles a user's values: support is the default, and resistance concentrates on policy violations rather than on disagreement about reasons. That is close to the pattern Elio is trying to avoid, where acceptance tracks the source's role rather than the reasons (compare [[02 - Research/Cognitive Autonomy/Social Sycophancy (ELEPHANT) - Cheng et al. 2025|ELEPHANT]]). But high support is not itself sycophancy: most users' values in ordinary tasks (e.g. "efficiency", "clarity") are reasonable to support.

## Relevance to Elio
- Gives a concrete operationalisation and taxonomy of "expressed value" that could be reused to audit Elio's own conversations over time, which is the longitudinal study this paper did not do.
- Value mirroring is a measurable proxy for one failure of [[01 - Vision & Philosophy/Influence vs Authority|Influence vs Authority]]: adopting the user's value framing because the user holds it.
- Supports the distinction in [[01 - Vision & Philosophy/Values and Motivations|Values and Motivations]] between values and contextual goals: context-specific value expression looks more like goal-relative justification than enduring judgement.

## Useful quotations or passages
- "it is impossible to fully determine underlying values from conversational data alone" (§5.1; verified v1)
- "Claude mirrors user values mostly during support and rarely during resistance." (§3.4; verified v1)

## Related
- [[Utility Engineering - Mazeika et al. 2025]]
- [[Constitutional AI - Bai et al. 2022]]
- [[02 - Research/Identity and Cognition/Character Training - Anthropic 2024|Character Training - Anthropic 2024]]
- [[Literature Synthesis - Value Formation, Stability and Revision]]
