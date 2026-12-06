---
title: "Generative Agents - Park et al. 2023"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Joon Sung Park, Joseph C. O'Brien, Carrie J. Cai, Meredith Ringel Morris, Percy Liang, Michael S. Bernstein]
year: 2023
doi: 10.1145/3586183.3606763
url: https://arxiv.org/abs/2304.03442
tags: [memory-stream, reflection, retrieval, salience, long-term-memory, emergent-behavior, simulation]
related: []
---

# Generative Agents - Park et al. 2023

## Citation
Park, J. S., O'Brien, J. C., Cai, C. J., Morris, M. R., Liang, P., & Bernstein, M. S. (2023). *Generative Agents: Interactive Simulacra of Human Behavior.* In Proceedings of the 36th Annual ACM Symposium on User Interface Software and Technology (UIST '23), San Francisco, CA. DOI: 10.1145/3586183.3606763. Preprint: arXiv:2304.03442. Accessed: 2026-12-06.

**Verification (2026-12-06):** Checked against the full text of arXiv:2304.03442v2 (6 Aug 2023, PDF; UIST '23 layout): §1, §4.1 (retrieval), §4.2 (reflection), §6.1-6.5 (controlled evaluation), §7 (end-to-end evaluation), §8.2 cost remark. Retrieval constants, reflection threshold, failure modes and quotations confirmed. One error corrected (evaluation is human-rated, not LLM-judged); one quotation's location corrected. Not checked: appendix interview questions in detail.

## Research question
What architecture lets LLM agents maintain long-term coherence - remembering, retrieving, and reflecting on a growing record of experience - so they behave believably across days of interaction?

## Method
The architecture has three parts. **(1) Memory stream:** a long list of natural-language *memory objects*, each with a description, creation timestamp, and most-recent-access timestamp. **(2) Retrieval:** given the current situation, memories are scored by a weighted sum of three components - *recency* (exponential decay over hours since last access, decay factor 0.995), *importance* (an LLM-rated poignancy score, 1-10), and *relevance* (cosine similarity of text embeddings to the query). Scores are min-max normalised, weights set to 1, and the top memories fitting the context window are injected (§4.1; confirmed). Recency decay changes only the *retrieval score*; nothing is removed from the stream. **(3) Reflection and planning:** when the summed importance of new events crosses a threshold (150 in their implementation; "roughly two or three times a day", §4.2), the agent synthesises higher-level *reflections* - abstract inferences that are stored back into the stream as retrievable memories, "including pointers to the memory objects that were cited" (§4.2), so each reflection carries a link to its evidence. Planning decomposes daily intentions recursively into actions. Twenty-five agents inhabit the "Smallville" sandbox; two evaluations (controlled interview and two-day end-to-end) test behaviour and ablations. In the controlled evaluation, 100 Prolific participants ranked interview responses from the full architecture, three ablations and a crowdworker-authored condition, and ranks were converted to TrueSkill ratings (§6.3-6.5).

## Main findings
Agents produced believable individual and emergent social behaviour; from a single seed ("throw a Valentine's Day party") invitations spread and agents coordinated to attend. Ablations showed observation, planning, and reflection each contribute critically to believability (full architecture rated most believable; the no-observation/no-reflection/no-planning condition worst, μ = 21.21; §6.5). In the party scenario the invitation reached 12 agents and five attended (Figure 9, §7.1.2). The most common failure modes were failure to retrieve relevant memories and fabrication ("embellishments") to memory.

## Limitations
Believability was rated by human evaluators (§6.3) (corrected 2026-12-06: harvest said "largely qualitative/LLM-judged"); believability is not accuracy, and the end-to-end results are descriptive. Agents were costly to run: simulating 25 agents for two days cost "thousands of dollars in token credits" and took multiple days (§8.2). Context-window limits cap how much of the stream is visible. The importance score is an LLM judgement, not a calibrated signal. Main-text details checked against the v2 PDF on 2026-12-06; appendix numbering is `unverified`.

## Critical assessment
*Interpretation.* The memory stream is the most influential design in this literature: it treats memory as *append-only natural language plus a retrieval policy*, and its recency/importance/relevance triad is still the default baseline. Reflection is the genuinely novel move - it is early, explicit *belief formation* (synthesising observations into generalisations), which is closer to Elio's concern than MemGPT's paging. But the stream never deletes, never resolves contradictions, and importance is a single-shot score fixed at creation (§4.1); there is no mechanism for revising or retiring a memory once written. Recency decay (factor 0.995 per sandbox hour since last retrieval) is a soft, retrieval-level form of forgetting - an unused memory becomes less likely to surface, much like ACT-R's base-level activation decay - but it is time-based, not contradiction-based, and is offset by importance and relevance, so a contradicted memory is never demoted *because* it was contradicted. Reflections' citation pointers are a rudimentary provenance link from a belief-like statement to its evidence.

## Relevance to Elio
Directly relevant: the recency/importance/relevance retrieval function and the reflection loop are the conceptual ancestors of Elio's salience-weighted recall and self-summarisation. Its silence on contradiction, decay-to-forgetting, and self-initiated goals is precisely the space Elio explores.

## Useful quotations or passages
- "a long-term memory module that records, in natural language, a comprehensive list of the agent's experiences" (§1 Introduction, not the Abstract; verified v2).
- "Recency assigns a higher score to memory objects that were recently accessed... Our decay factor is 0.995." (Section 4.1; verified v2).
- "Reflections are generated periodically; in our implementation, we generate reflections when the sum of the importance scores for the latest events perceived by the agents exceeds a threshold (150 in our implementation)." (Section 4.2; verified v2).

## Related
- [[MemGPT - Packer et al. 2023]]
- [[A-MEM - Xu et al. 2025]]
- [[Mem0 - Chhikara et al. 2025]]
