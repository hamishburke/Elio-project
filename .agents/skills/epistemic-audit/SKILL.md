---
name: epistemic-audit
description: Audit a note, set of notes or pending diff in the Elio vault for epistemic discipline - classify claims as observed fact, research finding, interpretation, hypothesis, proposal, decision or open question, and flag uncited claims, overstated certainty, hypotheses presented as facts and unsupported implementation claims. Use before merging substantive changes, when reviewing another agent's work, or when asked to check a note's rigour.
---

# Epistemic audit

Check that each claim is stated at the strength its evidence supports.

## Scope

Audit what you are asked to audit: a note, a folder, or the current diff (`git diff main...HEAD` or `git diff`). Do not rewrite the material during the audit; report first.

## Steps

1. **Extract substantive claims.** Skip navigation, headings and definitions that do not assert anything.

2. **Classify each claim** using the categories in `AGENTS.md`:
   - **Observed fact** - directly observed in an implementation, experiment or source. Needs a pointer to what was observed.
   - **Research finding** - needs an identifiable source (linked literature note) or reproducible experiment.
   - **Interpretation** - should be labelled as such.
   - **Hypothesis** - should be phrased as testable and ideally linked to an experiment or question.
   - **Proposal** - should not be phrased as accepted.
   - **Decision** - must link to an accepted ADR or an explicit user decision.
   - **Open question.**

3. **Flag problems**, each with location (file and heading or line) and a suggested fix:
   - Claim stated as fact or finding without evidence or citation.
   - Hypothesis or proposal written in settled language ("Elio will", "the system uses").
   - Implementation claim not supported by `05 - Implementation/Current Implementation.md`.
   - Decision language without an ADR.
   - Strong conclusion resting on an abstract, a single run or a single source.
   - Missing limitations or counter-evidence where they are known to exist.
   - Status drift: a note restating project stage instead of linking `Current State`.
   - Citations that cannot be found in the vault or could be fabricated - mark these `unverified`, never "fix" them by inventing details.
   - Literature claims whose figures do not appear in their `Verbatim passage` / primary source, that misattribute prior-work summaries to the cited paper, or whose `Verbatim passage` contradicts or inverts the stated direction (use `scripts/verify_literature_claims.py`).
   - Experiment figures aggregated over unvalidated or truncated model outputs without separating `invalid` from `false` (`outcome / valid` vs `valid / expected`).

4. **Report** as a short list ordered by severity: misleading claims first, then missing evidence, then labelling and style. Note anything done well that should be kept.

5. **Apply fixes only if asked.** When applying, prefer weakening the claim, labelling it, or adding a citation that already exists in the vault. Do not delete content that records disagreement or history.

## Rules

- The audit is not about agreeing or disagreeing with positions; it is about whether the stated confidence matches the evidence.
- Be specific. "Needs more evidence" without saying which claim and what evidence is not useful.
