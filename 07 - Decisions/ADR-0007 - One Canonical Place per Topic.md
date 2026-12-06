---
title: ADR-0007 - One Canonical Place per Topic
type: decision
status: accepted
created: 2026-12-06
updated: 2026-12-06
decision_id: ADR-0007
tags:
  - vault-structure
  - governance
related:
  - "[[ADR-0001 - Vault as Canonical Knowledge Base]]"
  - "[[ADR-0002 - Shared Agent Skills and Repository Checks]]"
  - "[[00 - Start Here/Vault Conventions]]"
---

# ADR-0007: One Canonical Place per Topic

## Status

Accepted on merge of the pull request that introduces it. On 2026-12-06 the user asked for the README to be improved and for duplication across the repository to be reduced, "and everything has one clear place". The specific consolidation below is the agent's implementation of that request, and the pull request review is where the user accepts or amends it. If the pull request is closed without merging, mark this record `abandoned`.

## Context

[[00 - Start Here/Vault Conventions|Vault Conventions]] already gave the project stage and the code inventory one owner each. Other changing facts had no owner and had started to drift:

- **Experiment results** were restated, often with figures, in Current State, Research Priorities, Roadmap, Experiment Index, Project Evolution, both logs, two architecture notes and a concept note, as well as in the experiment notes.
- **Agent rules** appeared in `AGENTS.md`, in an Agent Onboarding note, in Vault Conventions (privacy and Obsidian rules), and in the `orient` and `wrap-up` skills. Several copies had small differences.
- **Logs.** The Development Log and the Research Log recorded largely the same sessions, so the boundary between them did not hold.
- **Two context-selection concept notes:** `02 - Research/Memory and Context/Objective-Sensitive Context Selection` and `06 - Knowledge & Memory/Context Selection` gave the same central question, factor list and probe results. The Knowledge and Memory Index says Elio's own concepts belong in `06`.
- **Memory categories and metadata** were defined in both [[04 - Architecture/Memory Architecture]] and [[06 - Knowledge & Memory/Memory Taxonomy]].
- **Empty placeholders.** Four `05 - Implementation` stubs (Components, Technical Specifications, Infrastructure, Deployment) described things that do not exist. Two of them had a malformed heading.
- **A hand-kept inventory.** Vault Inventory held folder counts that had to be updated by hand and could be derived from the file tree.
- **The README** was a short Obsidian-only stub whose wiki-links do not work on GitHub.

## Decision

1. **Every kind of changing fact has one owner**, listed in the extended table in [[00 - Start Here/Vault Conventions#Canonical sources and drift prevention]]. Experiment results belong to the experiment note, and other notes state the implication and link. The table also covers research priorities, literature claims, memory and context concepts, logs, project evolution, agent rules, skills and templates.
2. **Folder roles carry a "not here" column** in Vault Conventions, to settle which folder wins when a note could fit two.
3. **`AGENTS.md` owns agent rules; Vault Conventions owns vault organisation.** Agent Onboarding was removed. Its task-brief and end-of-task report steps already live in the `orient` and `wrap-up` skills. Its point that the vault is fallible and should be challenged moved into `AGENTS.md`. The Obsidian section of `AGENTS.md` and the privacy section of Vault Conventions now point to each other instead of restating each other. The `orient` skill reads the list in `AGENTS.md` rather than keeping its own copy.
4. **One log.** The Research Log was merged into the [[09 - Logs & Development History/Development Log|Development Log]] under the same dates. Its unique content (harvest scope, verification corrections and the probe review) is marked "From the Research Log". Skills that wrote to the Research Log now write to the Development Log.
5. **One context-selection concept note.** The `02` note was merged into [[06 - Knowledge & Memory/Context Selection]]. Its unique content (evaluation challenge, literature grounding, extra candidate factor, next step) moved there, and its 20 inbound links were repointed. [[04 - Architecture/Context Engine]] keeps the pipeline; the concept note keeps the utility model and evidence.
6. **Memory Architecture links to Memory Taxonomy** for categories and metadata instead of redefining them.
7. **Empty implementation stubs removed.** Their guidance (what a specification, component, infrastructure or deployment note must contain, and the no-secrets rule) is kept in [[05 - Implementation/Implementation Index]] under "When implementation starts". The private-note link to historical setup discussion moved to [[05 - Implementation/Current Implementation]].
8. **Vault Inventory removed.** Folder counts can be produced with `find` when needed. Historical log entries that linked to it now name it in plain text.
9. **README rewritten** as the entry point for GitHub readers: what Elio is, the questions, how to read the vault, where things live and how to contribute. It uses standard Markdown links so they work on GitHub and in Obsidian. [[00 - Start Here/Home|Home]] remains the in-vault map and no longer duplicates the README.

## Options considered

- **Keep the duplicates and add cross-links.** Rejected: drift would continue, because every copy would still need updating.
- **Archive the merged notes instead of deleting them.** Rejected for these notes. Their content was merged rather than superseded, so no thinking is lost, and Git keeps the originals. `99 - Archive` stays reserved for superseded positions and designs.
- **Generate the inventory automatically in `vault_check.py`.** Deferred, because no current use needs the counts.

## Rationale

Status drift has already happened once in this project (2026-12-05, see [[00 - Start Here/Project Evolution]]). Each extra copy of a fact is a place where it can go stale. One owner per fact, with links elsewhere, is the rule ADR-0001 and Vault Conventions already applied to project stage; this decision applies it to everything else that changes.

## Evidence

The duplication listed under Context was found by reading the affected notes on 2026-12-06. No experimental claim was changed. Where a figure was removed from a summary note, it remains in the owning experiment note.

## Consequences

- Summary notes are shorter and depend on links, so readers follow one more link to see figures.
- Foundational notes in `01 - Vision & Philosophy` were not edited. [[00 - Start Here/Project Overview|Project Overview]] now links to [[01 - Vision & Philosophy/What Elio Is and Is Not]] instead of repeating it. It still overlaps [[01 - Vision & Philosophy/Research and Design Philosophy]] on the central idea. That overlap is left in place because Project Overview is the short summary and the philosophy note is the accepted full statement.
- The Project Evolution entry for the first probes was condensed. It now states the shift in understanding at the strength the same-day probe review set (observations and hypotheses, not findings), and links to the experiment notes for figures.

## Review or revisit

Revisit if a reader or agent cannot find where something belongs using the Vault Conventions tables, or if a new kind of changing fact appears that has no owner.
