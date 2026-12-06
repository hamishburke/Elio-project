---
title: "Looking Inward - Binder et al. 2024"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Felix J. Binder, James Chua, Tomek Korbak, Henry Sleight, John Hughes, Robert Long, Ethan Perez, Miles Turpin, Owain Evans]
year: 2024
doi: 10.48550/arXiv.2410.13787
url: https://arxiv.org/abs/2410.13787
tags: [introspection, self-prediction, self-model, privileged-access, llm]
related: []
---

# Looking Inward - Binder et al. 2024

## Citation
Binder, F. J., Chua, J., Korbak, T., Sleight, H., Hughes, J., Long, R., Perez, E., Turpin, M., & Evans, O. (2024). "Looking Inward: Language Models Can Learn About Themselves by Introspection." arXiv:2410.13787 [cs.CL]. https://arxiv.org/abs/2410.13787. Accessed: 2026-12-06.

**Verification (2026-12-06):** Checked against the full text of arXiv:2410.13787v1 (17 Oct 2024, PDF): Abstract, §3.1-3.2 (self- vs cross-prediction), behaviour-change experiment. Method, findings and all three quotations confirmed; one quantitative result added. Not checked: later arXiv versions or the ICLR camera-ready, the calibration experiments, appendix A.1.4 task list, and the reviewer comments cited under Limitations (`unverified`).

## Research question
Can an LLM acquire knowledge about itself that is not contained in or derivable from its training data - i.e. genuine introspection of its own internal states - rather than inference from observed behaviour?

## Method
Operational definition: introspection = acquiring knowledge that originates from internal states, not from training data. Models are finetuned to predict properties of their *own* behaviour in hypothetical scenarios (e.g. "Given input P, would your output favour the short- or long-term option?"). The key test: model M1 should predict M1's behaviour better than a separate model M2 trained on M1's ground-truth behaviour - evidence of privileged self-access. Experiments use GPT-4, GPT-4o and Llama-3 (70B), each finetuned to predict itself, with GPT-3.5 also used in cross-prediction pairs (Abstract; §3.2). They also deliberately modify M1's ground-truth behaviour to see whether self-prediction tracks it.

## Main findings
- M1 outperformed M2 at predicting M1's own behaviour, "even when M2 is generally more capable" - e.g. Llama-3-70B predicting itself vs GPT-4o predicting Llama-3-70B: "+17%" accuracy advantage (§1; §3.2) - providing evidence for introspection (privileged self-access) rather than mere self-modelling from data.
- M1 continued to predict its behaviour accurately even after the authors intentionally changed its ground-truth behaviour (by further finetuning M1 on a class of situations; Abstract, §1) (confirmed).
- The effect was obtained on simple tasks; the authors were *unsuccessful* on more complex tasks or those requiring out-of-distribution generalisation.

## Limitations
Success is limited to simple, in-distribution tasks. The paper does not establish a mechanism, and reviewers reportedly note the results do not definitively support introspection "as traditionally understood in cognitive science" - the authors concur they do not claim the full cognitive-science sense (`unverified`: from review commentary not checked on 2026-12-06). The paper itself reports models struggled on some behaviour properties, e.g. predicting the third word of their output (§3.1). Models are finetuned specifically to predict themselves, which may itself create the capability.

## Critical assessment
*Interpretation.* The "privileged access" framing is the important move: it distinguishes a self-model that merely recites training-derived facts about LLMs from one with causal access to its own computations. But the fact that the capability must be *finetuned in*, and fails to generalise, suggests current models do not have a robust persistent self - introspection here is a narrow, trainable task skill.

## Relevance to Elio
Elio requires a self-model stable enough to support belief revision and self-initiated objectives over time. Binder et al. give the methodological core (M1-vs-M2 self-prediction) for testing whether Elio's self-knowledge is genuinely internal or narrative, and set a sober bar: introspective access today is task-specific, not a general faculty.

## Useful quotations or passages
- "We define introspection as acquiring knowledge that is not contained in or derived from training data but instead originates from internal states." (Abstract; verified v1)
- "...the model M1 outperforms M2 in predicting itself, providing evidence for introspection." (Abstract; verified v1)
- "...we are unsuccessful on more complex tasks or those requiring out-of-distribution generalization." (Abstract; verified v1)

## Related
- [[Introspective Awareness - Lindsey 2025]]
- [[AI Welfare - Long et al. 2024]]
- [[Character Training - Anthropic 2024]]
