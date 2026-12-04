---
name: wrap-up
description: Finish a work session in the Elio vault. Distils findings from the conversation into canonical notes, adds a dated log entry, runs the vault checks and produces the end-of-task report. Use before ending any session that produced findings, decisions, changed notes or open questions.
---

# Wrap up

Conversations are not the durable record. Anything that matters beyond this session must end up in the vault.

## Steps

1. **List what this session produced.** Separate it into the epistemic categories from `AGENTS.md`: observed facts, research findings, interpretations, hypotheses, proposals, decisions, open questions.

2. **Route each item to its canonical home.**
   - Findings and interpretations: the relevant research, architecture or knowledge note (update it; do not create a near-duplicate).
   - Hypotheses and open questions: an existing experiment or question note, or use `capture-question`.
   - Proposals affecting foundational notes: `change-proposal`.
   - Decisions: only if the user explicitly accepted them. Use `decision-record`.
   - Project stage or implementation status: only via `update-current-state`.
   - Personal or sensitive context: `private-context`.

3. **Add a log entry.**
   - `09 - Logs & Development History/Development Log.md` for project and vault work.
   - `09 - Logs & Development History/Research Log.md` for research sessions without a standalone output.
   - Use a `## YYYY-MM-DD` heading (append under today's heading if it exists). Keep entries to a few bullets that link to the durable outputs. Do not paste conversation content.
   - If the project's understanding materially changed, also add an entry to `00 - Start Here/Project Evolution.md`.

4. **Update metadata.** Set `updated:` to today on every note you changed. Add new notes to the relevant index or Map of Content (see `moc-maintain`).

5. **Run the checks.** `python3 scripts/vault_check.py`. Fix errors. Fix warnings you introduced.

6. **Report to the user:**
   - What was investigated or changed.
   - Key findings and the evidence for them.
   - What remains uncertain.
   - Decisions made, if any (and who made them).
   - Files created or modified.
   - Suggested next step, only if one is justified.

## Rules

- Never record a result, citation, decision or implementation status that did not actually occur.
- Do not put private material in logs, commit messages or the report unless the user explicitly asks.
- Do not commit or push unless the user has asked you to.
