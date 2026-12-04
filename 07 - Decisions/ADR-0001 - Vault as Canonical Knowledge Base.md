---
title: ADR-0001 - Vault as Canonical Knowledge Base
type: decision
status: accepted
created: 2026-12-04
updated: 2026-12-04
---

# ADR-0001: Vault as Canonical Knowledge Base

## Status

Accepted.

## Context

The project is expected to involve the user and multiple AI agents over a period of years. Important knowledge cannot remain scattered across chat histories or tied to one interface.

## Decision

Use a portable Markdown-based vault as the canonical human- and agent-readable knowledge base. Obsidian is the primary reading and writing interface, but the vault must remain useful without Obsidian.

## Consequences

- Use standard Markdown and YAML.
- Keep source code in repositories, not duplicated in notes.
- Record important findings and decisions in the vault.
- Provide agent operating instructions.
- Use Git for history and collaboration where practical.
- Avoid making community plugins essential to the meaning of the vault.

## Review conditions

Revisit if the vault becomes difficult to maintain, concurrent editing becomes unsafe, or a more suitable portable knowledge system emerges.
