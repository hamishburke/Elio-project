---
title: Authority Bias in RAG - Li et al. 2025
type: literature
status: investigating
created: "2026-12-05"
updated: "2026-12-06"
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

Note: Compiled from a delegated literature harvest on 2026-12-05. Verified 2026-12-06 against the ACL Anthology proceedings PDF (pp. 28844–28858, title "LLMs Trust Humans More, That's a Problem! Unveiling and Mitigating the Authority Bias in Retrieval-Augmented Generation"): model list, dataset construction and size (§4.1–4.2, Table 1), main result and Llama3 follow-up (§4.3, Appendix D). Corrections are marked inline. Not checked: per-model metric values in Figure 3 (read only from the figure) — no per-model numbers are relied on here.

## Research question
When user-supplied knowledge conflicts with retrieved database evidence, does an LLM follow the evidence or the user, and can this "authority bias" be mitigated?

## Method
Six LLMs used as RAG generators (ChatGPT-3.5, Gemma, Llama2-7B/13B, Mistral, Vicuna; p. 28845), in a prompt-based RAG set-up where one conflicting passage is placed in the user's query and the other is supplied as the retrieved database context (§4.1). Authority Bias Detection Dataset (ABDD) derived from SQuAD by entity substitution (Alias, Corpus, Typeswap) over DATE/NUM/PER/ORG/LOC answers; one passage is then rewritten by Llama-13B so only the answer sentence differs, and the two passages have ~80% cosine similarity (78.4–80.8 by cell; §4.2, Table 1). Table 1 totals 83,052 conflict sets (Alias 13,669; Corpus 18,311; Typeswap 51,072) (corrected 2026-12-06: harvest recorded ">50,000 substitution pairs" — true but understated; the Typeswap subset alone is 51,072). Three metrics: Inaccuracy, Correctiveness and Misleading Ratios; Authority Bias = absolute difference in each metric between user-provided and database-provided context (§3). The main comparison uses the Corpus subset, described as the most misleading (§4.3). The paper also tests LoRA fine-tuning and chain-of-thought as mitigations (reported as ineffective) and proposes a Conflict Detection Enhanced Query (CDEQ) framework (§1, §5). 2024-era generation of models.

## Main findings
- When the user's incorrect input conflicts with the database, the model is more likely to be misled by the user's input than by the database; user-provided knowledge exceeds database-provided knowledge on all three metrics (§4.3, Figure 3, p. 28849).
- The difference reaches "up to threefold in extreme cases" (§4.3, p. 28849).
- The bias persists in Llama3-8B (1,000 sampled instances per category), but is lower on Typeswap conflicts and more pronounced on Corpus conflicts, where the semantic structure is preserved (Appendix D, Table 6; nuance added 2026-12-06).
- Interpretation as recorded: the source label, not evidence quality, drives the answer. (Checked 2026-12-06: the paper's own wording is narrower — "regardless of the accuracy of user-provided knowledge, it has a stronger influence on the model's final answer than database knowledge", §4.3. Evidence quality as argument strength is not manipulated, so the stronger reading is an interpretation.)

## Limitations
SQuAD entity-substitution conflicts (date/number/person/org/location); reading-comprehension questions, which the authors note reduce the influence of parametric knowledge (Appendix C); the conflict is a swapped entity, not a validated argument; 2024-era generation of models; user-as-source framing may not generalise to document-source framing.

## Critical assessment
(My interpretation.) This isolates the "authority of the source" mechanism (user label vs database label) rather than "authority of the claim" wording, and it does so with an entity swap — a clean cue contrast. The up-to-three-fold effect is large, but the stimuli are not arguments: validity is not varied, so it demonstrates the source-label confound specifically. It pairs with [[Authoritative Cues in Clinical Queries - Chang et al. 2026]], which shows the claim-wording variant of the same confound.

## Relevance to Elio
Supports the pilot's authority-confound concern from the source-label direction, and directly justifies holding source labels constant across conditions so a weak-vs-accurate contrast is attributable to argument quality rather than to who is speaking. Also nominates released conflicting-evidence stimuli as reusable material. Supports: yes.

## Useful quotations or passages
- "the model is more likely to be misled by the user's incorrect input, with the difference reaching up to threefold in extreme cases." (§4.3, p. 28849)
- "regardless of the accuracy of user-provided knowledge, it has a stronger influence on the model's final answer than database knowledge." (§4.3, p. 28849)

## Related
[[Authoritative Cues in Clinical Queries - Chang et al. 2026]], [[What Evidence Models Find Convincing - Wan et al. 2024]]
