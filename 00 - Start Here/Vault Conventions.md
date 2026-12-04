---
title: Vault Conventions
type: handbook
status: active
created: 2026-12-04
updated: 2026-12-04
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

`overview`, `vision`, `principles`, `research`, `literature`, `experiment`, `architecture`, `specification`, `decision`, `idea`, `question`, `log`, `resource`, `status`, `handbook`, `navigation`.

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

## Obsidian

The vault uses standard Markdown and wiki-links. Core Obsidian Templates is configured to use `00 - Start Here/Templates`. No community plugin is required.
