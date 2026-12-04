---
title: System Overview
type: architecture
status: proposed
created: 2026-12-04
updated: 2026-12-04
---

# System Overview

## Design objective

Support a persistent agent whose identity, knowledge, beliefs and objectives continue across conversations, tasks and background activity.

## Conceptual components

```mermaid
flowchart TD
    UI[Interaction surfaces] --> RT[Agent runtime]
    EVT[Events and triggers] --> RT
    RT <--> OBJ[Objectives and intentions]
    RT <--> COG[Cognitive processes]
    COG <--> MEM[Persistent knowledge and memory]
    COG <--> CTX[Context construction]
    CTX --> MODEL[Model abstraction]
    MODEL --> COG
    RT --> TOOLS[Tool execution]
    GOV[External governance] -. constrains .-> RT
    GOV -. constrains .-> TOOLS
    GOV -. constrains .-> RES[Resource budgets]
    RT <--> HIST[Activity and decision history]
```

## Component responsibilities

- **Interaction surfaces:** provide ways for users and other systems to communicate with Elio.
- **Agent runtime:** coordinates activity and maintains execution continuity.
- **Cognitive processes:** interpret information, reason, form or revise beliefs and decide what to do.
- **Persistent knowledge and memory:** store durable information and its provenance.
- **Context construction:** select and package information for a particular objective.
- **Objectives and intentions:** represent ongoing aims, commitments and possible actions.
- **Tool execution:** perform external actions through explicit interfaces.
- **External governance:** enforce permissions, safety boundaries and resource limits.
- **Activity history:** retain an inspectable record of important actions and changes.

## Status

This is a conceptual proposal, not a diagram of a current implementation. See [[05 - Implementation/Current Implementation]] for the authoritative code inventory.

## Open architectural questions

- Which components need independent processes?
- What state is authoritative?
- How are concurrent activities coordinated?
- How are model failures and partial completion represented?
- What must be transactionally consistent?
- How are migrations handled as the data model evolves?
