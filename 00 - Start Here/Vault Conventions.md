---
title: Vault Conventions
type: handbook
status: active
created: 2026-12-04
updated: 2026-12-05
---

# Vault Conventions

## Folder structure

| Folder | Purpose |
|---|---|
| `00 - Start Here` | Orientation, status, conventions and templates |
| `01 - Vision & Philosophy` | Stable project intent and principles |
| `02 - Research` | Literature, concepts and evidence |
| `03 - Experiments` | Testable investigations and results |
| `04 - Architecture` | System design and technical boundaries |
| `05 - Implementation` | Build plans, specifications and implementation status |
| `06 - Knowledge & Memory` | Memory and knowledge-system research/design |
| `07 - Decisions` | Accepted decisions and their rationale |
| `08 - Ideas & Questions` | Unresolved or immature thinking |
| `09 - Logs & Development History` | Chronological progress and retrospectives |
| `10 - Resources` | External sources, datasets and reference material |
| `99 - Archive` | Superseded or abandoned material retained for history |
| `Private Notes` | Local-only personal context; Git-ignored and not part of the public repository |

## Personal and private context

Use `Private Notes/` for personal, embarrassing, intimate or otherwise sensitive context that helps explain a project note but should not be published with the vault. The folder is excluded by `.gitignore`.

When a public note needs that context, keep its public text appropriately brief and add an Obsidian link to the relevant private note or heading, such as `[[Private Notes/Personal Context#Relevant heading]]`. Write private notes candidly and with enough detail to preserve the user's meaning and relevant circumstances. Clearly distinguish what the user reported, what was directly observed and what is an interpretation; retain uncertainty and update outdated context.

Git-ignore is not encryption: private files may still be captured by local backups or sync services. Do not store credentials or recovery secrets here. Keep any information requiring stronger protection in an appropriate secure store. Never copy private material into tracked notes, commits or public summaries without the user's explicit request.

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

Give each changing fact one canonical home. These ownership rules prevent summaries from turning into competing sources of truth:

| Information | Canonical note | Rule for other notes |
|---|---|---|
| Overall project stage and active priorities | [[Current State]] | Link here; do not restate a dated status snapshot. |
| Repositories, code inventory and implementation evidence | [[05 - Implementation/Current Implementation]] | Link here; only claim implementation with source evidence. |
| Intended future work | [[05 - Implementation/Roadmap]] | Treat as plans, not evidence that work has begun or shipped. |
| Accepted project choices | [[07 - Decisions/Decision Index]] and linked decision records | Do not infer decisions from proposals or discussion. |
| Component design | The relevant note in `04 - Architecture` | Keep its proposal/acceptance/implementation status local and link implementation evidence to the canonical inventory. |

When a canonical fact changes, update its owning note first, then fix stale references elsewhere in the same change. Prefer links over copied status text. If two notes conflict, flag the conflict and resolve it in the canonical note; do not silently choose whichever version looks newer.

## Obsidian

The vault uses standard Markdown and wiki-links. Core Obsidian Templates is configured to use `00 - Start Here/Templates`. No community plugin is required.
