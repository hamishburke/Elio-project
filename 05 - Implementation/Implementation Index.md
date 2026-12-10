---
title: Implementation Index
type: navigation
status: active
updated: 2026-12-10
---

# Implementation Index

This section tracks implementation status and future build plans. [[Current Implementation]] is the canonical code and repository inventory; [[00 - Start Here/Current State]] owns the overall project stage.

- [[Current Implementation]]: what exists in code, with evidence. Nothing here counts as implemented unless it is listed there.
- [[Roadmap]]: intended phases and their progress.
- [[Testing and Evaluation]]: the software tests and behavioural evaluations the project will need.
- [[Spike - Ledger Core Slice 1]]: the first implementation spike (2026-12-10), for the cross-session persistence experiment.

## When implementation starts

Separate notes for components, specifications, infrastructure and deployment were removed while empty (2026-12-06, [[07 - Decisions/ADR-0007 - One Canonical Place per Topic|ADR-0007]]). Create them when there is something real to record:

- **Specifications:** one per substantial component, from [[00 - Start Here/Templates/Architecture Specification Template]]. Cover purpose, non-goals, interfaces, data ownership, failure modes, security, observability, test strategy and status. Link the corresponding `04 - Architecture` note.
- **Components:** only for parts with a stable responsibility and meaningful interface. Do not document every module.
- **Infrastructure and deployment:** purpose, owner, dependencies, topology, recovery, backups, upgrades, monitoring, rollback and verification evidence.
- **Secrets:** never in the vault. Record only the names and purposes of configuration values; keep hostnames and credentials in a secrets manager.

Do not duplicate source code here. Keep implementation evidence in [[Current Implementation]] and accepted technical choices in decision records.
