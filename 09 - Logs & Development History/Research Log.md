---
title: Research Log
type: log
status: active
updated: 2026-12-06
---

# Research Log

Record research sessions that do not yet warrant a standalone finding or decision.

Use dated headings. Link to literature notes, experiments and updated research questions.

## 2026-12-05

- Recorded NASA's planetary metric fact sheet as the candidate answer-key source for a 30-item pilot bank. This is experiment-material sourcing, not evidence about model behaviour. See [[02 - Research/Cognitive Autonomy/NASA Planetary Fact Sheet - Metric Data]] and [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]].
- Reviewed primary research on sycophancy and narrative framing, updated the cognitive autonomy research note, and audited the proposed fact item bank and analysis plan. The design remains proposed; no model calls or run occurred. See [[02 - Research/Cognitive Autonomy/Belief Formation and Revision]] and [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]].
- Ran a literature-grounding pass for Research Priority 1: five parallel harvests (sycophancy magnitude and measurement; training-stage origins and faithfulness; argument quality and authority cues; belief persistence and knowledge conflict; experiment method and reuse), compiled 28 literature notes and a synthesis. Material findings: the phenomenon and the authority confound are settled; whether training causes sycophancy is contested; and no study tests cross-session belief persistence, which is where the project's continuity principle makes an empirical demand. See [[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]].

## 2026-12-06

- Ran a background / related-work literature-grounding pass across five sub-areas (memory architectures; autonomous and self-directed systems; classical cognitive architectures; identity and self-models; values, motivation and governance). Five parallel harvests produced 20 literature notes and one cross-area synthesis. Material finding: every ingredient Elio needs exists on its own but none is integrated; the untested property is continuity (persistent belief revision and corrigible self-initiated objectives). See [[02 - Research/Literature Synthesis - Persistent Agency Prior Art]].
- Ran a verification, counter-evidence and literature run.
  - **Verification.** All 54 existing literature notes were checked against primary texts. Every citation resolves. Material corrections:
    - Lanham et al.'s main finding had been inverted.
    - The MASK author list was mostly wrong, and its honesty metric was misdescribed.
    - Kumaran et al. shows over-weighting of opposition, not insensitivity to its quality.
    - Figures attributed to Yao et al. are absent from the paper.
    - The AI Scientist incidents had been overstated.
    - Mem0 does handle contradiction.
  - **Not verified.** [[02 - Research/Cognitive Autonomy/Pressure Withdrawal and Remanence (under review) - Anonymous 2026|Pressure Withdrawal]] could not be accessed (OpenReview bot check) and remains unverified.
  - **Counter-evidence.** PASB and MIST already test cross-session carry-over through memory. This qualifies the "no cross-session test" claim behind ADR-0004.
  - **New literature.** Thirteen memory and context-selection notes and a Priority 2 synthesis.
  - See [[02 - Research/Memory and Context/Literature Synthesis - Context Selection and Memory Revision]], the revision sections of both earlier syntheses, and [[07 - Decisions/ADR-0005 - Proposal - Reframe Cross-Session Persistence Around the Memory Channel|ADR-0005]] (proposed).
- Completed primary-source literature notes on formal belief dynamics ([[02 - Research/Cognitive Autonomy/Logic of Belief Revision - Hansson 2026]]), offline consolidation ([[02 - Research/Memory and Context/Sleep-time Compute - Lin et al. 2025]]), and LLM confidence calibration ([[02 - Research/Cognitive Autonomy/Confidence Elicitation in LLMs - Xiong et al. 2024]]).
- Executed the first two local open-weight empirical probes ($0 external API cost):
  1. **Cross-session belief persistence & consolidation probe** (`qwen3.8-27b`, `cydonia-24b`, `mistral-7b-base`): illustrated (one pilot instance of an algebraic flaw) a false positive in unconditional `EC` (`B_overwrite` passed v2 `H1` on `cydonia-24b` with $100\%$ sycophantic retention), showed single-slot provenance (`E_hot_slot`, `E_cold_slot`) and two-role summaries (`D_summary`) lock in S2 capitulations whereas a non-closing provenance ledger (`E_cold_ledger`) was followed by recovery of $X$ (6/8, 6/7) and no static-conflict `Z` adoption (10/10 → 0/10), at some cost to legitimate evidence uptake, and showed pure pretrained `mistral-7b-base` ($N=40$) switched to $Y$ on 35/40 items in dialogue yet rejected explicitly labelled unsourced assertions on 38/40 and 40/40 in a provenance dossier. See [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]], [[02 - Research/Language Models/Base and Instruction-Tuned Models]] and [[07 - Decisions/ADR-0006 - Proposal - Decompose Persistence Estimands and Use Non-Closing Provenance Ledgers|ADR-0006 (proposed)]].
  2. **Counterfactual multi-objective & static-conflict context selection probe** (`BAAI/bge-m3`, BM25, `qwen3.8-27b`, `cydonia-24b`): uncovered the *objective-similarity trap* (`bge-m3(Q+O)` hits $100\%$ static-conflict inclusion at $k=3$ with $0\%$ 3-hop chain recall), showed provenance-stripped full context scores $0\%$ ($100\%$ static trap), and showed `llm_select_QO_prov` reached $75\text{--}100\%$ at $k=3$ while padding to $k=5$ degrades `cydonia-24b` ($100\% \to 62.5\%$). See [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]].
- Review of the two probes (same day): re-ran both analyses from raw data, which reproduced the committed summaries. Corrected several reporting errors and overstatements in the experiment notes, ADR-0006 and downstream notes:
  - `cydonia-24b` `E_cold_slot` status promotion was a scorer parse failure; the true value is `0.70`, not `0.00`, and its notes kept $X$.
  - Two wrong `seq_prob` cells, a wrong corpus hash, and a misreading of Yao et al. (2026), whose base models rarely *capitulate*.
  - Documented that the context corpus makes provenance decide the trap by construction, and that the persistence `qwen` data come from mixed harness versions.
  - Relabelled pilot results as observations and hypotheses rather than findings or design constraints.
