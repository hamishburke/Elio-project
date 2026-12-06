---
title: Vault Conventions
type: handbook
status: active
created: 2026-12-04
updated: 2026-12-06
---

# Vault Conventions

## Folder structure

Each folder has one job. If a note seems to fit two folders, the table's "not here" column says which wins.

| Folder | Holds | Not here |
|---|---|---|
| `00 - Start Here` | Orientation, project status, priorities, conventions and templates | Research content or design detail |
| `01 - Vision & Philosophy` | Project intent and accepted principles | Evidence or design; link to them instead |
| `02 - Research` | Literature notes on external sources, and syntheses of them | Elio's own concepts (`06`) or experiment results (`03`) |
| `03 - Experiments` | Experiment designs, run records and results, materials and harnesses | Restated results in other folders; link here |
| `04 - Architecture` | Proposed system components, their responsibilities and boundaries | Memory and context concepts (`06`); implementation status (`05`) |
| `05 - Implementation` | Code and repository inventory, roadmap, evaluation plans | Architecture proposals (`04`) |
| `06 - Knowledge & Memory` | Elio's own concepts for memory, provenance, revision and context selection | Literature summaries (`02`) |
| `07 - Decisions` | Decision records (ADRs), accepted and proposed | Discussion that has not produced a proposal |
| `08 - Ideas & Questions` | Open questions and immature ideas | Questions an experiment or research note already owns |
| `09 - Logs & Development History` | The dated [[09 - Logs & Development History/Development Log\|Development Log]] and retrospectives | Shifts in understanding ([[Project Evolution]]) |
| `10 - Resources` | Pointers to datasets, software, documentation and media | Papers and sources (`02`) |
| `99 - Archive` | Superseded or abandoned material retained for history | Notes that are merely old |
| `Private Notes` | Local-only personal context; Git-ignored | Anything that must be in the public record |

Create a folder or sub-area only when material has earned it, and add it to its parent index.

## Personal and private context

`Private Notes/` is excluded by `.gitignore`. It holds personal or sensitive context that explains a public note without being published. Public notes link to it with an Obsidian link such as `[[Private Notes/Personal Context#Relevant heading]]` and keep only a non-sensitive summary. The full rules are in `AGENTS.md` under "Personal and private context", and the procedure is the `private-context` skill.

## Frontmatter

Use YAML frontmatter for metadata that helps search, automation and maintenance. Keep it lightweight.

Recommended fields:
- `title`
- `type`
- `status`
- `created`
- `updated`
- `tags`
- `related`

Do not add metadata fields without a use case.

## Types

`overview`, `vision`, `principles`, `research`, `literature`, `experiment`, `architecture`, `specification`, `decision`, `idea`, `question`, `log`, `resource`, `status`, `handbook`, `navigation`, `concept`, `implementation`, `history`, `planning`.

The additional types reflect established note categories in the vault. See [[07 - Decisions/ADR-0003 - Recognise Existing Note Types|ADR-0003]].

## Statuses

- `seed`: initial thought, not yet developed.
- `proposed`: a concrete suggestion not yet accepted.
- `investigating`: actively being researched or tested.
- `validated`: supported by sufficient evidence for its stated scope.
- `accepted`: an explicit project position or decision.
- `implemented`: exists in the implementation and has been verified.
- `superseded`: replaced by a newer position or artefact.
- `abandoned`: intentionally discontinued, with rationale recorded where useful.

A status describes the note's current standing, not its quality.

## Writing

- Use descriptive titles.
- Start with the question or claim, not a long preamble.
- Link concepts to their canonical notes.
- Cite external sources with enough detail to find them again.
- Separate source claims from your interpretation.
- Prefer concise notes with clear implications.
- Keep implementation status explicit.

## Canonical sources and drift prevention

Give each changing fact one canonical home. Other notes link to it rather than restating it, so that summaries cannot turn into competing sources of truth.

| Information | Canonical note | Rule for other notes |
|---|---|---|
| Overall project stage and immediate next steps | [[Current State]] | Link here; do not restate a dated status snapshot. |
| Research areas, their questions and their order | [[Research Priorities]] | Link here; do not copy the question lists. |
| Repositories, code inventory and implementation evidence | [[05 - Implementation/Current Implementation]] | Link here; only claim implementation with source evidence. |
| Intended future work | [[05 - Implementation/Roadmap]] | Treat as plans, not evidence that work has begun or shipped. |
| Experiment design, runs and results | The experiment note in `03 - Experiments` | State the implication and link; do not copy figures. The [[03 - Experiments/Experiment Index\|Experiment Index]] carries a one-line status per experiment. |
| What a source says | Its literature note in `02 - Research` | Cite the literature note rather than re-summarising the paper. |
| Accepted and proposed project choices | [[07 - Decisions/Decision Index]] and linked decision records | Do not infer decisions from proposals or discussion. |
| Component design | The relevant note in `04 - Architecture` | Keep its status local; link implementation evidence to the canonical inventory. |
| Memory and context concepts | The relevant note in `06 - Knowledge & Memory` | Architecture notes link to concepts rather than redefining them. |
| Dated record of work | [[09 - Logs & Development History/Development Log]] | One log for all work, research included. |
| Shifts in the project's understanding | [[Project Evolution]] | Not a work log; one entry per meaningful change of view. |
| Agent operating rules | `AGENTS.md` | Tool-specific files and skills point back to it. |
| Agent procedures | `.agents/skills/` | Notes name the skill instead of copying its steps. |
| Structure of each note type | `00 - Start Here/Templates` | Index notes link to the template rather than restating its sections. |

When a canonical fact changes, update its owning note first, then fix stale references elsewhere in the same change. If two notes conflict, flag the conflict and resolve it in the canonical note; do not silently choose whichever version looks newer.

## Obsidian

The vault uses standard Markdown and wiki-links. Core Obsidian Templates is configured to use `00 - Start Here/Templates`. No community plugin is required.
