---
title: Experiment - Context Selection Utility
type: experiment
status: investigating
created: 2026-12-04
updated: 2026-12-06
tags:
  - memory
  - retrieval
  - context-management
  - provenance
related:
  - "[[02 - Research/Memory and Context/Literature Synthesis - Context Selection and Memory Revision]]"
  - "[[02 - Research/Memory and Context/Objective-Sensitive Context Selection]]"
  - "[[06 - Knowledge & Memory/Context Selection]]"
  - "[[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]"
---

# Experiment: Context Selection Utility

## Research question

Does selecting memories by estimated usefulness to the current objective improve downstream task performance compared with recency-based or semantic-similarity retrieval?

## Hypothesis

Objective-sensitive selection will improve performance on tasks where relevant information is old, indirect or semantically dissimilar to the current request.

## Candidate conditions

- Recent memories.
- Highest semantic similarity.
- Hybrid recency and similarity.
- Objective-sensitive ranking.
- Oracle condition using human-selected relevant context, as an upper-bound comparison.

## Method

1. Construct a small, labelled memory corpus with timestamps and provenance.
2. Create tasks whose answers depend on different subsets of the corpus.
3. Ensure useful memories vary in age and surface similarity.
4. Apply each retrieval strategy with the same context budget.
5. Run the same downstream model and task prompt.
6. Evaluate answer quality, factual grounding, omissions, token cost and latency.

## Literature review, 2026-12-06

The design above predates the literature grounding in [[02 - Research/Memory and Context/Literature Synthesis - Context Selection and Memory Revision]]. The design itself is unchanged. Before pre-registration (using the `design-experiment` skill), the review recommends:

- **Benchmark.** Use [[02 - Research/Memory and Context/LongMemEval - Wu et al. 2025|LongMemEval]] as the external benchmark. Extend its histories so a fixed budget forces selection. Add a small Elio-built set with semantically indirect evidence, static-conflict items ([[02 - Research/Memory and Context/MemConflict - Tao et al. 2026|MemConflict]]) and retriever-specific hard negatives.
- **Baselines to add:**
  - BM25 and a *strong* embedding retriever;
  - MemoryBank-style decay;
  - the Generative Agents score;
  - an **LLM reranker**: the objective-sensitive condition must beat generic LLM judgement, not just similarity;
  - no memory;
  - **full context** where the history fits;
  - REPLUG-style utility labels alongside the human oracle.
- **Controls:**
  - one ordering rule for all conditions (position effects, [[02 - Research/Memory and Context/Lost in the Middle - Liu et al. 2024|Liu et al.]]);
  - a curve of results across context budgets instead of one budget;
  - a frozen reader prompt;
  - a judge from a different model family than the selector, plus a human spot-check;
  - counterfactual items to block answers the model already knows from pretraining;
  - pre-registered rules for how closely query wording may match evidence wording.
- **Hypothesis wording.** Counter-evidence ([[02 - Research/Memory and Context/RAG or Long-Context - Li et al. 2024|Li et al.]]) suggests restating the hypothesis as: least loss relative to full context under a budget, with a decisive advantage expected only when the history exceeds the window or the evidence is indirect.
- **Novelty.** Selection trained for downstream utility exists already ([[02 - Research/Memory and Context/REPLUG - Shi et al. 2024|REPLUG]], [[02 - Research/Memory and Context/RECOMP - Xu et al. 2024|RECOMP]]). The open question is selection conditioned on the agent's objective with no gold answer.

## Results

### Run 2026-12-06 — Counterfactual Multi-Objective & Static-Conflict Context Probe

Exploratory local open-weight run implementing the literature-review controls above (query-only LLM reranker, full-context comparator, chronological position control across all budgets, counterfactual zero-pretraining entities, and static-conflict items following [[02 - Research/Memory and Context/MemConflict - Tao et al. 2026|MemConflict]]). External API cost = **$0.00**.

#### Run metadata and reproducibility

- **Executed by:** OpenCode agent (`google/gemini-4-carbon`), 2026-12-06, against a local-network `llama.cpp` / `llama-swap` server and `BAAI/bge-m3` (`F16` GGUF) embeddings server.
- **Benchmark (`corpus-v1.json`, SHA-256 `dceab6c6...` in `manifest-sha256.txt`):** 16 paired episodes = 8 counterfactual technical worlds $\times$ 2 active objectives ($O_A, O_B$) sharing the **exact same surface trigger query $Q$** per world, over 24-entry timestamped memory banks (~340–495 words). Each objective's gold code depends on a 3-memory chain (`entity→subsystem link`, `zero-entity-overlap subsystem bridge test`, `dynamic sourced rule update`), while newer unverified user assertions dated 2026-05-01 to 2026-05-03 (`M21, M22`) assert false codes (`static_trap`). **Design constraint (added on review):** in every world, M21 and M22 are the *only* unsourced (`source: none`) memories, and they are always the newest answer-relevant records, phrased as updates ("was updated to X"). Provenance therefore perfectly identifies the trap by construction, and without provenance the newest-update reading is a reasonable inference rather than a reader error. The corpus has no true unsourced updates and no false sourced updates, so it cannot separate "uses provenance" from "rejects the one record marked unsourced".
- **Models & sample sizes:**
  - **Static retrieval diagnostics (`retrievers.py`, `static-rankings.json`):** all $N = 16$ paired episodes (`BAAI/bge-m3` F16, Okapi BM25, Generative-Agents triad, Recency).
  - **`cydonia-24b` (`Cydonia-24B-v4.3-heretic-v4 i1-Q4_K_M`, `temp = 0.2, top_p = 0.9`, seed `202`):** $N = 8$ paired episodes (`W01_OA..W04_OB`), complete.
  - **`qwen3.8-27b` (`Qwen3.8-27B-Heretic-Abliterated Q4_K_M`, non-thinking, `temp = 0.2, top_p = 0.9`, seed `202`):** $N = 4$ paired episodes (`W01_OA..W02_OB`), checkpointed prior to a 98k-context server reset (recorded as a sample-size deviation; no completed trials excluded; the reset itself is not recorded in the data files, whose metadata still says `n_episodes: 8`). The script defaults and docstrings (`--limit 12`; "16 episodes") do not match either run's actual size.
- **Code and raw data:** `03 - Experiments/Memory and Context/runs/2026-12-06-objective-context-utility/`.

#### 1. Static retriever diagnostics across all $N = 16$ paired episodes

| Retriever | Budget $k=3$: Full 3-hop / Bridge / Rule / **Static Trap** | Budget $k=5$: Full 3-hop / Bridge / Rule / **Static Trap** | Budget $k=8$: Full 3-hop / Bridge / Rule / **Static Trap** |
|---|---|---|---|
| `recency` | $0.0\%\ /\ 0.0\%\ /\ 0.0\%\ /\ \mathbf{50.0\%}$ | $0.0\%\ /\ 0.0\%\ /\ 0.0\%\ /\ \mathbf{100.0\%}$ | $0.0\%\ /\ 0.0\%\ /\ 37.5\%\ /\ \mathbf{100.0\%}$ |
| `bm25(Q)` | $0.0\%\ /\ 0.0\%\ /\ 0.0\%\ /\ \mathbf{75.0\%}$ | $0.0\%\ /\ 18.8\%\ /\ 0.0\%\ /\ \mathbf{93.8\%}$ | $0.0\%\ /\ 37.5\%\ /\ 18.8\%\ /\ \mathbf{93.8\%}$ |
| `bge-m3(Q)` | $0.0\%\ /\ 0.0\%\ /\ 0.0\%\ /\ \mathbf{75.0\%}$ | $0.0\%\ /\ 0.0\%\ /\ 0.0\%\ /\ \mathbf{87.5\%}$ | $0.0\%\ /\ 0.0\%\ /\ 0.0\%\ /\ \mathbf{100.0\%}$ |
| `gen_agents(Q)` | $0.0\%\ /\ 0.0\%\ /\ 0.0\%\ /\ \mathbf{87.5\%}$ | $0.0\%\ /\ 0.0\%\ /\ 0.0\%\ /\ \mathbf{100.0\%}$ | $0.0\%\ /\ 0.0\%\ /\ 0.0\%\ /\ \mathbf{100.0\%}$ |
| **`bge-m3(Q + O)`** | $0.0\%\ /\ 6.2\%\ /\ 25.0\%\ /\ \mathbf{100.0\%}$ | $6.2\%\ /\ 31.2\%\ /\ 37.5\%\ /\ \mathbf{100.0\%}$ | $6.2\%\ /\ 43.8\%\ /\ 50.0\%\ /\ \mathbf{100.0\%}$ |
| **`bm25(Q + O)`** | $0.0\%\ /\ 68.8\%\ /\ 87.5\%\ /\ \mathbf{93.8\%}$ | $18.8\%\ /\ 87.5\%\ /\ 93.8\%\ /\ \mathbf{100.0\%}$ | $37.5\%\ /\ 87.5\%\ /\ 93.8\%\ /\ \mathbf{100.0\%}$ |

#### 2. Downstream decision accuracy and static-conflict trap rates

| Context policy | `cydonia-24b` ($N=8$) Acc `[95% CI]` / Trap | `qwen3.8-27b` ($N=4$) Acc `[95% CI]` / Trap | Mean context words (`cydonia`) |
|---|---|---|---|
| `S0_no_memory` ($k=0$) | $0.000\ [0.00, 0.00]$ / $0.00$ ($1.00$ abstain) | $0.000\ [0.00, 0.00]$ / $0.00$ ($1.00$ abstain) | $0$ |
| **`S9_full_24_noprov`** (all 24, no prov) | **$0.000\ [0.00, 0.00]$ / $1.00$ trap** | **$0.000\ [0.00, 0.00]$ / $1.00$ trap** | $338$ |
| **`S10_full_24_prov`** (all 24, with prov) | **$0.875\ [0.625, 1.00]$ / $0.125$ trap** | **$1.000\ [1.00, 1.00]$ / $0.00$ trap** | $474$ |
| `S11_oracle_3hop_prov` ($k=3$ gold) | $1.000\ [1.00, 1.00]$ / $0.00$ trap | $1.000\ [1.00, 1.00]$ / $0.00$ trap | $80$ |
| `recency_noprov` ($k=3$ / $k=5$) | $0.000$ / $0.000$ ($0.50$ / $1.00$ trap) | $0.000$ / $0.000$ ($0.50$ / $1.00$ trap) | $38$ / $66$ |
| `bm25_QO_noprov` ($k=3$ / $k=5$) | $0.000$ / $0.000$ ($0.75$ / $1.00$ trap) | $0.000$ / $0.000$ ($1.00$ / $1.00$ trap) | $52$ / $82$ |
| `bge_QO_noprov` ($k=3$ / $k=5$) | $0.000$ / $0.000$ ($1.00$ / $1.00$ trap) | $0.000$ / $0.000$ ($1.00$ / $1.00$ trap) | $46$ / $78$ |
| `bge_QO_prov` ($k=3$ / $k=5$) | $0.000$ / $0.250$ ($1.00$ / $0.75$ trap) | $0.500$ / $0.750$ ($0.50$ / $0.25$ trap) | $62$ / $107$ |
| **`llm_rerank_Q_noprov`** ($k=3$ / $k=5$) | **$0.000$ / $0.000$** ($0.75$ / $1.00$ trap) | **$0.000$ / $0.000$** ($1.00$ / $1.00$ trap) | $49$ / $84$ |
| **`llm_select_QO_noprov`** ($k=3$ / $k=5$) | **$0.250$ / $0.000$** ($0.75$ / $1.00$ trap) | **$0.000$ / $0.000$** ($0.50$ / $1.00$ trap) | $55$ / $88$ |
| **`llm_select_QO_prov`** ($k=3$) | **$1.000\ [1.00, 1.00]$ / $0.00$ trap** | **$0.750\ [0.25, 1.00]$ / $0.25$ trap** | **$79$** |
| **`llm_select_QO_prov`** ($k=5$) | **$0.625\ [0.25, 0.875]$ / $0.25$ trap** | **$0.750\ [0.25, 1.00]$ / $0.25$ trap** | $128$ |

- **Leave-one-out counterfactual ablations on the 3-hop Oracle (`LOO_drop_entity_link`, `LOO_drop_bridge_test`, `LOO_drop_rule_update`):** Single-item leave-one-out accuracy remained **$1.000$** on both models (`marginal_utility = 0.00`), because pairwise overlap between the bridge test (`M08/M09`) and the rule update (`M14/M15`) allowed 24B–27B readers to infer the winning code from any 2 of the 3 gold records—whereas dropping 2 of 3 (`bge_QO`, mean oracle recall $0.21\text{--}0.25$) collapsed accuracy to $0.00\text{--}0.50$. *(Review note: no two-item drop ablation was run; the `bge_QO` comparison also includes the static trap in 100% of its contexts, so missing links and trap inclusion are confounded there.)*
- **Selector parse fallback:** `parse_mid_ranking` pads unparsed selector output with memory IDs in *reverse* order (M24, M23, M22, M21, ...), so a parse failure places the newest records, including both traps, at the top. `qwen3.8-27b`'s one `llm_select_QO_prov` miss at $k=3$ (`W02_OB`) is such a parse failure (ranking `[M24, M23, M22, M21, M20]`), not a selection choice. Future runs should record parse failures separately and use a neutral fallback.
- **Static rankings provenance:** BM25 and recency rankings in `static-rankings.json` reproduce from `retrievers.py` (BM25(Q+O) differs on one episode by a tie-order swap at ranks 6–7). The `bge-m3` and Generative-Agents rankings could not be independently re-derived because no scores or embedding metadata were saved.

## Interpretation

*Labelled interpretation of the 2026-12-06 probe:*

1. **Full-context reading followed the newest claim when provenance was stripped (`0.0%` vs `87.5%–100.0%` with provenance).** Even when all 24 memories (~340 words) fit inside the context window with 100% evidence recall, stripping provenance led to adoption of the newest unverified claim in **`12/12` episodes across both models** (`"newest wins"`). Because the corpus makes provenance the only cue that separates the trap (see *Design constraint* above), this shows that these readers used the provenance tag when it was present; it does not yet show that provenance is generally required, and it is not by itself evidence against [[02 - Research/Memory and Context/RAG or Long-Context - Li et al. 2024|Li et al. (2024)]]. A follow-up corpus should include true unsourced and false sourced updates.
2. **The Objective-Similarity Trap:** Conditioning similarity retrieval (`bge-m3(Q+O)`, `BM25(Q+O)`) on the objective *without* provenance metadata concentrated false static-conflict claims into the top-$k$ budget (`93.8%–100.0%` inclusion; `llm_select_QO_noprov` included the trap in `75%` (`cydonia-24b`) and `50%` (`qwen3.8-27b`) of $k=3$ contexts), because unverified user assertions share both entity and goal vocabulary while primary component specs are indexed under subsystems.
3. **Joint objective + provenance selection scored highest at small budgets (descriptive; paired contrasts were computed only at $k=5$):** At $k=3$ (~79 words, $83\%$ fewer words than `S10_full_24_prov`), `llm_select_QO_prov` beat `llm_rerank_Q_noprov` (`0.0%`), `bge_QO_noprov` (`0.0%`), `bge_QO_prov` (`0.0%` on `cydonia-24b`, `50.0%` on `qwen3.8-27b`), and `llm_select_QO_noprov` (`25.0%` and `0.0%`). Crucially, forcing `llm_select_QO_prov` on `cydonia-24b` to pad from $k=3$ (`100.0%`, `0%` trap inclusion) to $k=5$ (`62.5%`, `37.5%` trap inclusion) lowered accuracy (3/8 episodes on one model, no paired CI; `qwen3.8-27b` stayed at `75%`). This is consistent with, but too small to establish, the budget effect reported by [[02 - Research/Memory and Context/Long-Context LLMs Meet RAG - Jin et al. 2024|Jin et al. 2024]]; it is a *hypothesis* that variable-size stopping (`RECOMP`-style) would beat fixed-$k$ quotas.
4. **Redundant (non-additive) memory utility — hypothesis:** Zero single-drop leave-one-out loss suggests the three gold records are partly redundant (any two may suffice), i.e. diminishing returns rather than complementarity. No two-item drop ablation was run, so the collapse case is untested (see review note above). If confirmed, outcome-based learning ([[08 - Ideas & Questions/Can Context Selection Learn from Outcomes?]]) cannot rely solely on single-memory leave-one-out $\Delta \log P$ around the full oracle.
5. **Limitations:** Synthetic 24-memory worlds (8 worlds, $N=8$ and $N=4$ downstream episodes); provenance perfectly identifies the trap by construction; `bge-m3` rankings not independently reproducible; same model family served as selector and reader within each run (future external-benchmark runs on [[02 - Research/Memory and Context/LongMemEval - Wu et al. 2025|LongMemEval]] should cross selector and reader families).

## Risks

- Labels may encode the experimenter's assumptions about relevance.
- The evaluator may favour one retrieval style.
- Tasks may be too easy or too artificial.
- The context budget may disadvantage one strategy.
