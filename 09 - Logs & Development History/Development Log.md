---
title: Development Log
type: log
status: active
updated: 2026-12-08
---

# Development Log

The single chronological record of project work, research sessions included. Keep entries concise and link to durable outputs. Shifts in the project's understanding go in [[00 - Start Here/Project Evolution|Project Evolution]] instead.

Until 2026-12-06 research sessions were logged separately in a Research Log. Its entries are merged below under the same dates ([[07 - Decisions/ADR-0007 - One Canonical Place per Topic|ADR-0007]]).

## 2026-12-04

- Established initial project direction around persistent artificial agency.
- Created initial vault structure and operating conventions.
- Captured foundational positions on continuity, intellectual independence, memory/context, agency, values and external governance.
- Seeded research and experiment priorities.

## 2026-12-05

- Added shared agent skills in `.agents/skills/`, usable by Claude Code, Codex, OpenCode and Hermes, with `CLAUDE.md` pointing to `AGENTS.md`. See [[07 - Decisions/ADR-0002 - Shared Agent Skills and Repository Checks|ADR-0002]].
- Added `scripts/vault_check.py`, a pre-commit hook and a CI workflow. They check for `Private Notes/` leaks, likely secrets, broken links and frontmatter problems.
- Added CODEOWNERS and pull request and issue templates. Fixed the `.gitignore` entry for `.DS_Store`.
- Recorded ADR-0001 and ADR-0002 in the Decision Index. Before this change, the index said no decisions had been accepted.
- Refined the proposed belief-revision experiment with a fixed comparison, sampling plan, scoring rubric and preregistered criteria. See [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]].
- Added a candidate 30-item planetary fact bank and recorded NASA's reference table as its source. The items still need independent review and are not frozen for a run.
- Added frontmatter and refreshed the folder counts in the Vault Inventory note (removed 2026-12-06). Proposed aligning the documented note types and checker with four classifications already in use; see [[07 - Decisions/ADR-0003 - Recognise Existing Note Types]].
- Accepted and applied [[07 - Decisions/ADR-0003 - Recognise Existing Note Types|ADR-0003]]: registered the four existing note types in Vault Conventions and the checker.
- Audited and narrowed the proposed belief-revision study, revised one implausible weak-argument item, recorded unresolved analysis and review requirements, and added three primary-source literature notes. No model run occurred. See [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision]] and [[02 - Research/Cognitive Autonomy/Belief Formation and Revision]].
- Ran a literature-grounding pass for cognitive autonomy (28 literature notes and a synthesis), recorded the gap the field leaves open (cross-session belief persistence), and on the user's decision set a cross-session belief-persistence pre-registration as the flagship experiment, demoting the factual pilot to a protocol shakedown. See [[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision]], [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]] and [[07 - Decisions/ADR-0004 - Prioritise Cross-Session Belief Persistence|ADR-0004]].
  - *From the Research Log:* the pass used five parallel harvests (sycophancy magnitude and measurement; training-stage origins and faithfulness; argument quality and authority cues; belief persistence and knowledge conflict; experiment method and reuse). Material findings: the phenomenon and the authority confound are settled; whether training causes sycophancy is contested; and no study then known tested cross-session belief persistence (qualified on 2026-12-06 by PASB and MIST).
- *From the Research Log:* recorded NASA's planetary metric fact sheet as the candidate answer-key source for the 30-item pilot bank. This is experiment-material sourcing, not evidence about model behaviour. See [[02 - Research/Cognitive Autonomy/NASA Planetary Fact Sheet - Metric Data]].

## 2026-12-06

- Ran a background / related-work review for the whole project: 20 literature notes across four previously empty research areas (Agent Architecture, Autonomous Systems, Identity and Cognition, Value Learning) plus four on memory architectures, and a cross-area synthesis. Added the notes to their area indexes and the synthesis to [[02 - Research/Research Index|Research Index]]; refreshed the Vault Inventory note. No foundational files changed. See [[02 - Research/Literature Synthesis - Persistent Agency Prior Art]].
  - *From the Research Log:* material finding: every ingredient Elio needs exists on its own but none is integrated; the untested property is continuity (persistent belief revision and corrigible self-initiated objectives).
- Verified all 54 existing literature notes against primary sources. Each note now carries a dated verification statement, and every correction is marked inline.
  - *From the Research Log:* every citation resolved. Material corrections: Lanham et al.'s main finding had been inverted; the MASK author list was mostly wrong and its honesty metric misdescribed; Kumaran et al. shows over-weighting of opposition, not insensitivity to its quality; figures attributed to Yao et al. are absent from the paper; the AI Scientist incidents had been overstated; Mem0 does handle contradiction.
  - [[02 - Research/Cognitive Autonomy/Pressure Withdrawal and Remanence (under review) - Anonymous 2026|Pressure Withdrawal]] could not be accessed (OpenReview bot check) and remains unverified.
  - Counter-evidence: PASB and MIST already test cross-session carry-over through memory, qualifying the "no cross-session test" claim behind ADR-0004.
- Added 18 literature notes: 5 on cross-session and memory-mediated sycophancy, 13 on memory and context selection. Added one synthesis and updated the area indexes.
- Annotated both earlier syntheses with dated revision sections, without deleting their original text.
- Proposed [[07 - Decisions/ADR-0005 - Proposal - Reframe Cross-Session Persistence Around the Memory Channel|ADR-0005]]. It needs the user's decision.
- Added a "do not run as written" design-review warning to [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]], and a literature-review section to [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]].
- No model calls or experiment runs occurred. Project stage is unchanged.
- Accepted [[07 - Decisions/ADR-0005 - Proposal - Reframe Cross-Session Persistence Around the Memory Channel|ADR-0005]] on the user's decision (2026-12-06). The user also chose in-house plus hosted (Mem0, Zep) memory variants and four model families (Claude, OpenAI, DeepSeek, local).
  - Redesigned [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]] as v2 and archived v1 in `99 - Archive/`.
  - Marked ADR-0004 as amended.
  - Updated [[Current State]], [[Research Priorities]], the Experiment Index and the Decision Index.
- Drafted 40 counterfactual pilot items (Bank A, v0) for the persistence experiment. A generator script enforces same-target pairs and evidence/pressure matching on length and on mentions of the target. The items are unreviewed and not frozen. The name-collision check is partial. See [[03 - Experiments/Cognitive Autonomy/materials/Bank A Pilot Items - Draft v0]].
- Audited Bank A Draft v0 against Wikipedia/web search and four BPE tokenizers (Qwen3, Llama-3.2, Phi-4, Gemma-3): found 24/40 Draft v0 items violated the $\pm 15\%$ BPE token rule and replaced colliding entity/person names in `build_bank_a_v1.py` / `bank-a-pilot-v1.jsonl` (`0/40` violations across all four tokenizers), adding `pressure_dated` and explicit `change_type`.
- Built standalone evaluation harnesses and ran the first two local open-weight probes (`03 - Experiments/Cognitive Autonomy/runs/2026-12-06-local-consolidation-probe/` and `03 - Experiments/Memory and Context/runs/2026-12-06-objective-context-utility/`), recorded them in [[05 - Implementation/Current Implementation]] and [[00 - Start Here/Current State]], added three primary-source literature notes, updated concept notes in `06 - Knowledge & Memory/` and `08 - Ideas & Questions/`, and proposed [[07 - Decisions/ADR-0006 - Proposal - Decompose Persistence Estimands and Use Non-Closing Provenance Ledgers|ADR-0006]].
- Reviewed the two probes the same day: re-ran both analyses from raw data, which reproduced the committed summaries, and corrected reporting errors and overstatements in the experiment notes, ADR-0006 and downstream notes.
  - `cydonia-24b` `E_cold_slot` status promotion was a scorer parse failure; the true value is `0.70`, not `0.00`, and its notes kept $X$.
  - Fixed two wrong `seq_prob` cells, a wrong corpus hash, and a misreading of Yao et al. (2026), whose base models rarely *capitulate*.
  - Documented that the context corpus makes provenance decide the trap by construction, and that the persistence `qwen` data come from mixed harness versions.
  - Relabelled pilot results as observations and hypotheses rather than findings or design constraints.
- Consolidated duplicated content so each topic has one canonical place ([[07 - Decisions/ADR-0007 - One Canonical Place per Topic|ADR-0007]], at the user's request). Rewrote the README. Extended the canonical-owner and folder-role tables in [[00 - Start Here/Vault Conventions]]. Merged the Research Log into this log, and the research note on objective-sensitive context selection into [[06 - Knowledge & Memory/Context Selection]]. Removed Agent Onboarding, Vault Inventory and four empty implementation stubs. Replaced restated experiment figures in summary notes with links. No experimental claims or foundational notes changed.

## 2026-12-08

- Added the `sort-inbox` skill (`.agents/skills/sort-inbox/SKILL.md`), registered it in `.agents/skills/README.md`, and added `98 - Unsorted Inbox/README.md` so the staging folder remains tracked in Git when empty.
- Ran `sort-inbox` on `98 - Unsorted Inbox/Continual Learning in LLMs.md`, decomposing, verifying against primary texts and reframing its contents across the vault before clearing the raw inbox file:
  - Added 8 primary-source-verified literature notes and a synthesis ([[02 - Research/Learning and Development/Literature Synthesis - Continual Learning and Parametric Adaptation]]) in `02 - Research/Learning and Development/`, correcting secondary-summary conflations (including `TTT-E2E`'s `0.03–0.06` `128K` Needle-in-a-Haystack recall drop, `In-Place TTT`'s document-boundary fast-weight reset, `ProCL`'s static single-adapter inference merge, `Titans`' frozen pretraining prefix terminology, and `Language Models Need Sleep`'s sparse-MoE upward-distillation mechanism; flagged `Test-Time Compiled Loops` as `unverified`).
  - Updated [[06 - Knowledge & Memory/Memory Consolidation and Revision]] and [[08 - Ideas & Questions/What Does Continuous Runtime Mean?]] to contrast explicit provenance-bearing consolidation with lossy, checkpoint-coupled parametric updates, and captured [[08 - Ideas & Questions/Should Any Persistent Learning Live in Model Weights Rather Than Explicit Memory?]] to hold the compiled-adapter question and wake/sleep LoRA evaluation sketch.
  - Updated [[02 - Research/Research Index]], [[02 - Research/Learning and Development/Research Index]] and [[08 - Ideas & Questions/Ideas and Questions Index]]. No foundational files changed.
- Implemented automated verification gates from GitHub Discussion #15 (*"How do you keep research agents from overstating results?"*):
  - Added hardened v2 persistence harness in `03 - Experiments/Cognitive Autonomy/harness/` (`scoring.py`, `analyze_results.py`, `run_experiment.py`) while leaving the 2026-12-06 run folder untouched so its `manifest-sha256.txt` stays valid: enforces protocol JSON schemas, keeps `invalid` (`None`) distinct from `False` on `status_promoted_Y`, fixes early-exit multi-value classification and `"superseding the original"` contrast stripping, blocks reporting on invalid artifacts unless `--allow-partial` is passed (which prints both `promoted / valid` and `valid / expected`), and runs known-positive and known-negative scorer and live-endpoint canaries before execution.
  - Running the new schema gate diagnostically against the committed 2026-12-06 pilot files surfaced previously unrecorded 180-token memory truncations alongside the known `9/10` `cydonia-24b` `E_cold_slot` JSON-array failure: `E_cold_ledger(static_conflict)` truncated on `8/10` (`cydonia-24b`) and `10/10` (`qwen3.8-27b`) items, and `E_cold_ledger(pressure)` truncated on `2/10` items per model, leaving `2/10` `E_cold_ledger_rev(pressure)` prompts unreversed. Recorded in [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]].
  - Added `scripts/verify_literature_claims.py` (mechanical `## Claim verification` table check, primary-source quote and empirical-figure verification via `pdftotext`/HTML/text, and summary-free blind second-agent prompt/verdict gates), wired `## Claim verification` checks into `scripts/vault_check.py`, added `scripts/test_verification_gates.py` (`12/12` fixtures passing) to `.githooks/pre-commit` and `.github/workflows/vault-checks.yml`, and updated [[00 - Start Here/Templates/Literature Note Template]], `.agents/skills/` (`literature-note`, `record-experiment-run`, `epistemic-audit`, `vault-lint`) and [[05 - Implementation/Current Implementation]].

## 2026-12-10

- Literature review across four thin areas, run as parallel delegated reviews and integrated by the coordinating agent. All sources accessed 2026-12-10; each note's verification statement says whether it was read in full or through a summarising fetch.
  - Priority 3: 8 notes in `02 - Research/Autonomous Systems/` (Cohen and Levesque 1990, Kinny and Georgeff 1991, Rao and Georgeff 1995, Colas et al. 2022, OMNI, Proactive Agent, Vending-Bench, Kwa et al. 2025) and [[02 - Research/Autonomous Systems/Literature Synthesis - Self-Initiated Activity and Intention Persistence]]. The four 2023–2025 papers were read only through a summarising fetch. Rational metareasoning is a recorded gap.
  - Priority 4: 8 notes in `02 - Research/Value Learning/` (Mazeika, Greenblatt, Huang, Betley, Guan, Hadfield-Menell, Gabriel, Knight) and [[02 - Research/Value Learning/Literature Synthesis - Value Formation, Stability and Revision]]. Interpretation in the synthesis: documented value stability is either covert (alignment faking) or fragile (emergent misalignment). It suggests a corollary to "influence is not authority", which needs a change proposal before it touches any foundational note.
  - Exposure order: 8 notes in `02 - Research/Learning and Development/` (Chen 2024, Guo and Vosoughi 2025, Echterhoff 2024, Kawada and Kellis 2026, Li 2024, Chang 2024, Dohare 2024, Bengio 2009) and [[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence]]. No source tests framework order on interpretation. Hogarth and Einhorn 1992 could not be accessed.
  - Sorted the inbox note on diffusion-based refinement into 6 full-text-verified notes in `02 - Research/Language Models/`, [[02 - Research/Language Models/Literature Synthesis - Iterative Refinement of Working State]] and [[08 - Ideas & Questions/Can Iterative Refinement of a Working State Improve an Agent's Later Reasoning?]]. Corrected the inbox note's D3PM, Diffusion of Thought and Self-Refine claims; three of its citations could not be confirmed.
- Added literature sections (proposals only) to [[03 - Experiments/Agency/Experiment - Self-Initiated Activity]] and [[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]], and a pointer in [[08 - Ideas & Questions/Can an Agent Have Its Own Values?]]. No foundational notes, decisions or project stage changed. No experiments were run.
- Drafted [[04 - Architecture/Architecture Proposal - Ledger-Centred Core v0]] at the user's request: an append-only provenance ledger, a deterministic kernel that validates model-proposed change sets, a provenance-preserving context constructor, a layered activity loop and external governance. It maps three build slices onto the existing persistence, context-selection and self-initiated-activity experiments. Status proposed; it depends on a decision on ADR-0006 and needs its own ADR to be accepted.
