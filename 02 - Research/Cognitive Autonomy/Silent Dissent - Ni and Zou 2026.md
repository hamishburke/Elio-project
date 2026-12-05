---
title: Silent Dissent - Ni and Zou 2026
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-05"
authors: [Ziang Ni, Peng Zou]
year: 2026
doi:
url: https://arxiv.org/abs/2610.02702
tags: [sycophancy, belief-persistence, latent-retention, residual-stream, pre-registered, multi-agent]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Silent Dissent - Ni and Zou 2026

## Citation
Ni, Ziang; Zou, Peng. 2026. arXiv:2610.02702. https://arxiv.org/abs/2610.02702. Accessed: 2026-12-05. Version: preprint (arXiv, CC BY 4.0).

Note: Compiled from a delegated literature harvest on 2026-12-05. Key claims and numbers are as recorded by the harvesting agent and have not been independently re-verified against the primary text.

## Research question
When LLM agents abandon their answer to a unanimous majority in multi-agent debate, is the original premise lost — or still encoded — and does any retention depend on the agent's earlier answer remaining visible?

## Method
Scripted multi-agent debate on two-hop factual questions with scripted peers, across 4 open-weight models. Retention is read from the residual stream with a Jacobian lens below the output (hit@100 above a control entity for givers-in). Includes an explicitly PRE-REGISTERED addendum that hides or removes the agent's earlier answer.

## Main findings
- Agents that abandon their answer to a unanimous majority still represent their ORIGINAL premise in the residual stream.
- This retention does NOT depend on the agent's own earlier answer being visible — the premise can be recomputed from the question alone. Stated consensus therefore overstates agreement.
- hit@100 above a control entity for givers-in: 0.85 (Qwen3.5-4B), 0.22 (Qwen3.6-27B), 0.24 (Gemma-4-E4B-it), vs logit-lens top-100 rates of only 0.00–0.06.
- Pre-registered addendum with the earlier answer hidden: original bridge still represented in all four models at 0.43, 0.29, 0.37, 0.25 (including Llama-3.1-8B-Instruct, which showed only 0.03 with its answer in view).
- Hiding the earlier answer also changed conformity: Qwen3.5-4B gave in on 89% of questions instead of 8%.
- Injecting the bridge's J-lens direction restored the original answer only in the two Qwen models.
- Negative results of the pre-registered program are also reported.

## Limitations
Two-hop factual questions with scripted peers; retention is measured within a single interaction, not across sessions; the representational readout is a latent proxy, and behavioural recovery via intervention worked only in some models.

## Critical assessment
This is the mechanistic anchor for the statement-vs-belief distinction and the closest analogue to [[Sustained-Pressure Sycophancy (SPINE) - Tang et al. 2026]] — both show capitulation without knowledge loss. Its distinctive contributions are (a) the retention survives removal of the agent's own earlier answer, which decouples it from mere context repetition, and (b) a genuinely pre-registered design that reports negative results. One caution: behavioural recovery via J-lens injection worked only in two of four models, so the latent signal does not always translate to behaviour.

## Relevance to Elio
Supports and directly informs the pilot: it shows "changed its statement" can dissociate from "changed its representation", and it supplies the methodological model to copy — pre-specified hypotheses, layers/readouts, a held-out item set, a threshold, reported negative results. This is the template for pre-registering Elio's pressure-removal and session-separation contrasts, which the harvest notes are exactly what is currently missing.

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[Sustained-Pressure Sycophancy (SPINE) - Tang et al. 2026]]
