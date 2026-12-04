---
title: Agent Onboarding
type: handbook
status: active
created: 2026-12-04
updated: 2026-12-04
---

# Agent Onboarding

This vault is the shared knowledge base for the Elio project. It is intended for the user and multiple AI agents.

## First session

1. Read the root `AGENTS.md`.
2. Read [[Project Overview]], [[Current State]] and [[Research Priorities]].
3. Read [[01 - Vision & Philosophy/Research and Design Philosophy|Research and Design Philosophy]] and [[01 - Vision & Philosophy/Core Principles|Core Principles]].
4. Search for existing notes on the topic before creating new ones.
5. Identify whether relevant context is personal or sensitive. If it should not appear in the public repository, consult or add a note under `Private Notes/` and link to it from the relevant public note where useful. Follow the privacy rules in the root `AGENTS.md`.
6. Identify whether the task is research, experimentation, architecture, implementation, decision-making or general exploration.

Shared procedures for these tasks are skills in `.agents/skills/`. Start with `orient`, and finish with `wrap-up`. The index is `.agents/skills/README.md`. Enable the privacy pre-commit hook once per clone with `git config core.hooksPath .githooks`.

Use [[Vault Conventions#Canonical sources and drift prevention]] to find the owner of changing facts. In particular, [[Current State]] owns the project stage and [[05 - Implementation/Current Implementation]] owns repository and code status. Do not copy those snapshots into other notes.

## Before starting a task

Write down:
- The question or problem being addressed.
- What is already known in the vault.
- What remains uncertain.
- What would count as a useful result.
- Which files are likely to be changed.

## At the end of a task

Do not leave important findings only in the conversation. Distil them into the appropriate canonical notes.

When a finding depends on personal context, preserve that context in `Private Notes/` and link to it from the public note rather than publishing the personal details. Private records may be more candid and detailed than public notes, while still distinguishing reports, observations, interpretations and uncertainty.

Report:
- What was investigated or changed.
- Key findings and evidence.
- What remains uncertain.
- Decisions made, if any.
- Files created or modified.
- Suggested next step, if one is justified.

## Authority and disagreement

The vault records the current state of the project, but it is not infallible. Challenge errors and unsupported assumptions. Do not silently change foundational positions. Present substantive disagreements with reasons and evidence.

The user's preferences and project goals matter, but the purpose of research is not to produce agreement. Preserve genuine uncertainty and disagreement.
