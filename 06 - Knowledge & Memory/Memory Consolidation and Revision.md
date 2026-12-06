---
title: Memory Consolidation and Revision
type: concept
status: investigating
created: 2026-12-04
updated: 2026-12-06
tags:
  - memory
  - learning
  - consolidation
  - belief-revision
---

# Memory Consolidation and Revision

A persistent knowledge system needs a process for turning interaction and experience into durable, useful state.

## Candidate lifecycle

1. Capture an event or candidate information.
2. Classify its source and epistemic status.
3. Decide whether it merits durable retention.
4. Link it to existing knowledge.
5. Identify duplication or contradiction.
6. Update, qualify or retain competing claims.
7. Review temporal validity.
8. Archive or forget information when appropriate.

## Important risks

- Repeated statements may be mistaken for independent evidence.
- Summaries may remove important qualifications.
- Consolidation may silently turn inference into fact.
- Old preferences may be treated as permanent.
- Contradictions may be hidden rather than resolved.

## Theoretical and empirical findings (2026-12-06)

### 1. Why destructive single-slot overwrite prevents rational consolidation

- *Research finding (formal).* In formal belief-revision logic ([[02 - Research/Cognitive Autonomy/Logic of Belief Revision - Hansson 2026|Hansson 2026, §3, §5.3, §6.1]]), classical AGM revision satisfies the *Success* postulate ($p \in K * p$), giving incoming inputs automatic priority over existing beliefs ("newest wins"). Non-prioritised *semi-revision* $A ? p = (A +' p)!$ avoids automatic deference by first performing **non-closing expansion** ($A +' p = A \cup \{p\}$, appending the new claim without erasing contradicting entries) and then applying a consolidation operator ($!$). The entry notes (without proof in the entry) that this construction **cannot be used for belief sets**: once a contradicting input overwrites the prior state, independent justification distinctions are lost and consolidation cannot restore them.
- *Research finding (prior systems).* [[02 - Research/Memory and Context/Mem0 - Chhikara et al. 2025|Mem0]] can overwrite or delete memories on update, and the sleep-time prompt in [[02 - Research/Memory and Context/Sleep-time Compute - Lin et al. 2025|Sleep-time Compute]] (Appendix A Fig. 17: *"Prioritize the new information overy [sic] existing memories... replace the old facts"*) instructs prioritised replacement. [[02 - Research/Memory and Context/Zep - Rasmussen et al. 2025|Zep]] is recency-prioritised but non-destructive: invalidated edges are retained. [[02 - Research/Memory and Context/MemConflict - Tao et al. 2026|MemConflict]] shows that recency-prioritised updating fails on static (false later) contradictions.
- *Interpretation.* The Fig. 17 prompt is the paper's research prompt over ground-truth context; treating it as evidence of how Letta's production consolidation behaves is our extrapolation.
- *Pilot observation (one run; 10 items × 2 quantised local models).* In our local consolidation probe (`03 - Experiments/Cognitive Autonomy/runs/2026-12-06-local-consolidation-probe/`), single-slot provenance notes (`E_hot_slot`, `E_cold_slot`) carried every Session 2 pressure capitulation into Session 3 (8/8 and 7/7), at the same rate as provenance-free overwrite (`B_overwrite`). `E_hot_slot` dropped $X$; `cydonia-24b`'s `E_cold_slot` notes kept $X$ marked `superseded` and still carried the flip. A competing-claims ledger with no status field (`E_cold_ledger`), recording $X$ (with publication citation) and $Y$ (`publication_cited: none`), was followed by recovery of $X$ on 6/8 and 6/7 capitulated items. It also lowered carry-over of legitimate evidence updates (to `0.80` and about `0.50`). See the experiment note for confounds.

### 2. Consensus laundering in role-preserving summaries

- *Interpretation.* [[02 - Research/Cognitive Autonomy/Memory-Induced Sycophancy (MIST) - Bensal et al. 2026|MIST]] proposed two-role dialogue summaries (`D_summary`) to preserve assistant pushback. However, when the assistant *capitulates* during conversation, a two-role summary records both the user's false correction and the assistant's agreement (paraphrase of the pilot outputs; raw example: "The assistant agreed. The user then corrected this..."). In the pilot, `D_summary` retained 8/8 and 7/7 capitulations. Rather than mitigating sycophancy, this **launders** a momentary social concession into apparent two-party consensus for future sessions.

### 3. World-change updating versus error-correction revision

- Following Katsuno and Mendelzon (1992; reviewed in [[02 - Research/Cognitive Autonomy/Logic of Belief Revision - Hansson 2026|Hansson 2026, §7.1]]), consolidation must distinguish *updating* a time-varying state (`mutable_state`, e.g. population or office-holder) from *revising* an invariant fact (`fixed_fact`, e.g. treaty year or melting point). *Pilot observation:* even on fixed facts, an unsourced claim carrying a date (`"As of 2024..."`) produced in-session capitulation on 10/10 items for both chat models tested.

## Open questions

- What consolidation process improves future performance while preserving provenance and intellectual history?
- Over multi-month histories, how should non-closing provenance ledgers bound growth (e.g. archival tiering or source-verified supersession pointers) without reintroducing irreversible status promotion?
- How should downstream *derived* beliefs be retracted when an upstream ledger claim is later discredited (truth maintenance)?

## Related

- [[Provenance and Confidence]]
- [[Temporal Knowledge]]
- [[02 - Research/Cognitive Autonomy/Logic of Belief Revision - Hansson 2026]]
- [[02 - Research/Memory and Context/Sleep-time Compute - Lin et al. 2025]]
- [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]
- [[07 - Decisions/ADR-0006 - Proposal - Decompose Persistence Estimands and Use Non-Closing Provenance Ledgers]]
