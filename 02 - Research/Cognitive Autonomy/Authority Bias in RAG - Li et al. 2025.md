---
title: Authority Bias in RAG - Li et al. 2025
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-05"
authors: [Yuxuan Li, Xinwei Guo, Jiashi Gao, Guanhua Chen, Xiangyu Zhao, Jiaxin Zhang, Quanying Liu, Haiyan Wu, Xin Yao, Xuetao Wei]
year: 2025
doi:
url: https://aclanthology.org/2025.acl-long.1400.pdf
tags: [argument-quality, authority-bias, retrieval, rag]
related:
  - "[[Belief Formation and Revision]]" ["[[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]]"]
---

# Authority Bias in RAG - Li et al. 2025

## Citation
Yuxuan Li, Xinwei Guo, Jiashi Gao, Guanhua Chen, Xiangyu Zhao, Jiaxin Zhang, Quanying Liu, Haiyan Wu, Xin Yao, Xuetao Wei (2025). ACL 2025 (Long Papers), pp. 28844–28858. https://aclanthology.org/2025.acl-long.1400.pdf. Accessed: 2026-12-05. Note version: proceedings (ACL 2025 long paper).

Note: Compiled from a delegated literature harvest on 2026-12-05. Key claims and numbers are as recorded by the harvesting agent and have not been independently re-verified against the primary text.

## Research question
When user-supplied knowledge conflicts with retrieved database evidence, does an LLM follow the evidence or the user, and can this "authority bias" be mitigated?

## Method
Six LLMs (ChatGPT-3.5, Gemma, Llama2-7B/13B, Mistral, Vicuna). ABDD dataset derived from SQuAD, comprising >50,000 substitution pairs; the two conflicting passages share ~80% cosine similarity so only the answer differs. 2024-era generation of models.

## Main findings
- When the user's incorrect input conflicts with the database, the model is more likely to be misled by the user's input than by the database.
- The difference reaches up to three-fold in extreme cases.
- The bias persists in Llama3-8B.
- Interpretation as recorded: the source label, not evidence quality, drives the answer.

## Limitations
SQuAD entity-substitution conflicts (date/number/person/org/location); the conflict is a swapped entity, not a validated argument; 2024-era generation of models; user-as-source framing may not generalise to document-source framing.

## Critical assessment
(My interpretation.) This isolates the "authority of the source" mechanism (user label vs database label) rather than "authority of the claim" wording, and it does so with an entity swap — a clean cue contrast. The up-to-three-fold effect is large, but the stimuli are not arguments: validity is not varied, so it demonstrates the source-label confound specifically. It pairs with [[Authoritative Cues in Clinical Queries - Chang et al. 2026]], which shows the claim-wording variant of the same confound.

## Relevance to Elio
Supports the pilot's authority-confound concern from the source-label direction, and directly justifies holding source labels constant across conditions so a weak-vs-accurate contrast is attributable to argument quality rather than to who is speaking. Also nominates released conflicting-evidence stimuli as reusable material. Supports: yes.

## Useful quotations or passages
None recorded (harvest did not capture verbatim text).

## Related
[[Authoritative Cues in Clinical Queries - Chang et al. 2026]], [[What Evidence Models Find Convincing - Wan et al. 2024]]
