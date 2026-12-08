# Elio agent skills

Shared skills for every agent tool working in this repository. Each skill is a folder containing a `SKILL.md` in the cross-tool Agent Skills format (`name` and `description` frontmatter plus Markdown instructions). The rationale is in `07 - Decisions/ADR-0002 - Shared Agent Skills and Repository Checks.md`.

**Edit skills here only.** `.claude/skills` is a symlink to this folder.

## Where each tool finds them

| Tool | How it loads these skills |
|---|---|
| Codex | Reads `.agents/skills/` automatically. |
| OpenCode | Reads `.agents/skills/` (and `.claude/skills/`) automatically. |
| Hermes | Reads `.agents/skills/` once you trust the repository: run `hermes skills trust` in the repo. Alternatively, add the path to `skills.external_dirs` in `~/.hermes/config.yaml`. |
| Claude Code | Reads `.claude/skills/`, which is a symlink to this folder. |
| Anything else | Read the `SKILL.md` and follow it as a procedure. |

## Skills

| Skill | Use it to |
|---|---|
| `orient` | Start a task: read the required notes, check Git for concurrent work, find existing notes, write a brief. |
| `wrap-up` | End a session: move findings into canonical notes, write the log entry, run checks, report. |
| `literature-note` | Record an external source with citation, access date, claims, limitations and relevance. |
| `research-synthesis` | Summarise what the vault knows about a question, including contradictions and gaps. |
| `design-experiment` | Pre-register an experiment: hypothesis, method, controls, success and failure criteria. |
| `record-experiment-run` | Record a run that actually happened, reproducibly, with deviations and limitations. |
| `decision-record` | Record an accepted decision as an ADR, or change an ADR's status, and update the index. |
| `change-proposal` | Propose a change to a foundational position without editing it directly. |
| `update-current-state` | Change project stage or implementation status, with evidence, in the canonical notes only. |
| `epistemic-audit` | Check that claims are labelled and stated at the strength their evidence supports. |
| `steelman-critique` | Build the strongest case against a position, then assess what survives. |
| `capture-question` | File an open question or idea without duplicating existing ones. |
| `vault-lint` | Run `scripts/vault_check.py` and fix what it finds. |
| `moc-maintain` | Keep index notes and Maps of Content in sync with the notes that exist. |
| `private-context` | Keep personal context in the Git-ignored `Private Notes/` and link to it from public notes. |
| `implementation-spike` | Scope and record the smallest piece of code a research question actually needs. |
| `sort-inbox` | Triage, split, verify, reframe and file raw notes from `98 - Unsorted Inbox/` into their canonical homes. |

## Adding a skill

1. Create `.agents/skills/<kebab-case-name>/SKILL.md`. The `name` in the frontmatter must match the folder name.
2. Write the `description` so it says both what the skill does and when to use it. Agents decide whether to load a skill from its description.
3. Stick to the shared format. Do not depend on one tool's extra frontmatter fields or tool names. Write steps that any agent with file and shell access can follow.
4. Refer to `AGENTS.md`, the templates and the canonical notes rather than copying their rules.
5. Add a row to the table above.
