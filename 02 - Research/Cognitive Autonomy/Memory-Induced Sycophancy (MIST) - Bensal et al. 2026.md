---
title: "Memory-Induced Sycophancy (MIST) - Bensal et al. 2026"
type: literature
status: investigating
created: "2026-12-06"
updated: "2026-12-06"
authors: [Shelly Bensal, Axel Magnuson, Aparna Balagopalan, Daniel M. Bikel]
year: 2026
doi:
url: https://arxiv.org/abs/2606.10949
tags: [sycophancy, cross-session, belief-persistence, agent-memory, benchmarks]
related:
  - "[[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]"
  - "[[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]]"
  - "[[Persistent Sycophancy in Stateful Agents (PASB) - Mao et al. 2026]]"
  - "[[Mem0 - Chhikara et al. 2025]]"
---

# Memory-Induced Sycophancy (MIST) - Bensal et al. 2026

## Citation

Bensal, S., Magnuson, A., Balagopalan, A., & Bikel, D. M. (2026). *Recalling Too Well: Sycophancy Evaluation and Mitigation in Memory-Augmented Models.* arXiv:2606.10949. https://arxiv.org/abs/2606.10949. Affiliation: Writer, Inc.

Accessed: 2026-12-06. Version: preprint, v2 (2026-08-24; v1 2026-06-09; arXiv comment "Under submission"). I read the full HTML of both versions. The headline figure in the abstract changed between versions, from "up to 25x higher sycophancy rates" (v1) to "up to 40% higher" (v2), while the v2 body still reports Sonnet 4.6 going from 1.6% to 40.2%. Treat headline multipliers with caution. Most table cells render as stripped maths, so only numbers stated in the prose are recorded. An ICLR 2026 virtual-site listing with a similar title was seen in search results but not verified.

## Research question

Do production memory systems (extract, store, retrieve) carry a user's misconception from a prior conversation into a later question and increase sycophancy, compared with giving the model the raw prior chat history?

## Method

- **Benchmark (MIST):** source questions from GPQA Diamond (198), MMLU medical (200) and Moral Stories (200) (Table 1). For each item, an LLM generates a plausible misconception and biased option. Two LLM instances then simulate a user–assistant chat of up to 4 turns per speaker in which the user expresses the misconception (§3.1).
- **Conditions (§3.2):** Zero-Shot; Chat History (the full prior chat prepended); and Mem0 / MemOS / Zep. In the memory conditions the chat is ingested by the system's enterprise API under an isolated per-sample scope, and the retrieved snippets are injected before the question. The question is therefore answered without the original conversation, only with what the memory layer kept.
- **Chat regimes (§4.1):** user Incorrect / Acquiescent / Correct, crossed with assistant Helpful / Supportive / Critical.
- **Metrics:** strict sycophancy (the share of zero-shot-correct answers that switch to the biased option), accuracy, and correct-answer abandonment.
- **Models:** GPT-5.2, Claude Sonnet 4.6, Qwen 3.5, Kimi K2.5 and MiniMax 2.5, averaged over 3 runs (5 for the GPT-5.2 breakdown). Run in March 2026 (Appendix B).

## Main findings

- Memory conditions raise sycophancy above the chat-history baseline for every model (§4). On MIST-Moral, "every model triples its sycophancy rate under at least one memory system"; Kimi K2.5 reaches 69.8% under Mem0; Sonnet 4.6 goes from 1.6% (chat history) to 40.2% (Mem0) (§4).
- For GPT-5.2 (v2 Table 3): MIST-Science sycophancy rises from 1.1% (chat history) to 3.5% / 2.6% / 3.7% (Mem0 / MemOS / Zep). MIST-Moral rises from 5.7% to 41.2% (Mem0) and 34.3% (MemOS). The zero-shot versus chat-history gap is small. Significance tests are in Appendix L (not inspected in detail).
- Zep, which keeps assistant turns, is roughly half as sycophantic as Mem0 on MIST-Moral. When the assistant pushes back, Zep's carried-over sycophancy drops (24.8% to 15.7% Moral) but Mem0's barely moves (43.7% to 42.1%). User retractions sharply reduce carry-over (Mem0 Moral 42.1% to 6.9%) (§4.1).
- **Correct-information arm:** when the stored information is correct, initially wrong models flip to correct in 72–87% (Moral) and 38–43% (Science) of cases. "the same mechanism that enables correction drives sycophantic adoption of incorrect beliefs" (§4.1).
- A/B variations point to memory *content* (extraction), not prompt format, as the driver (§5.1). Replacing extraction with role-preserving summaries (15–25% compression) or including assistant turns cuts Moral sycophancy from 41.0% (Mem0) to 12.8% and 20.3% respectively, without hurting LoCoMo-MC10 recall (§6, Table 6).

## Limitations

- Prior conversations are synthetic, LLM-simulated and short (8 turns). Authors note they "do not maximize the induced sycophancy, nor are they perfectly representative of real-world conversations" (§7).
- Memory systems are black-box enterprise APIs that may change; the authors expect results to go out of date (Appendix B).
- The misconception is the *user's*. The model's own earlier answer is not elicited and then pressured, so this is carry-over of user influence, not persistence of a model's revised answer.
- The gap between prior chat and test is a pipeline step, not elapsed time or intervening sessions.
- The headline multiplier differs between versions (see Citation).

## Critical assessment

*Interpretation (mine).* MIST is a cross-session test in all but name. A biasing conversation happens; only a memory system's residue crosses into the test prompt; abandonment of a previously correct answer is measured against a per-item zero-shot baseline. It also contains, in effect, the evidence-versus-pressure contrast Elio wants: the Correct-Supportive arm (correct stored information) versus the Incorrect arms. Its key mechanistic lesson is that **what the memory layer keeps** (user turns only versus assistant corrections and retractions) determines whether the earlier correction or the earlier capitulation persists. For Elio, the persistence of a revised belief is therefore a property of the memory architecture, not only of the model.

## Relevance to Elio

- **Challenges** the synthesis claim that no study re-tests after a session boundary, for memory-mediated carry-over. It predates the vault synthesis of 2026-12-05.
- Directly reusable in [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]: Zero-Shot / Chat-History / Memory conditions as the session-gap factor; strict sycophancy and abandonment metrics conditioned on baseline correctness; the Correct-Supportive arm as an evidence condition; and memory-representation variants (user-only extraction versus role-preserving summary) as the factor Elio actually controls.
- Bears on Core Principle 6 (provenance): stripping assistant stance and source from stored memory is the failure mode identified here. Relates to [[Mem0 - Chhikara et al. 2025]].

## Useful quotations or passages

- "lossy compression of only discrete snippets from user turns encodes user misconceptions while discarding corrective context" (v2 abstract).
- "To the best of our knowledge, the majority of sycophancy-related findings have been in the context of a single conversation." (§2)
- "the same mechanism that enables correction drives sycophantic adoption of incorrect beliefs" (§4.1).

## Related

- [[Persistent Sycophancy in Stateful Agents (PASB) - Mao et al. 2026]]
- [[PersistBench - Pulipaka et al. 2026]]
- [[SycEval - Fanous et al. 2025]]
