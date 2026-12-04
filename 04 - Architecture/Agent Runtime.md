---
    title: Agent Runtime
    type: architecture
    status: proposed
    created: 2026-12-04
    updated: 2026-12-04
    ---

    # Agent Runtime

## Purpose

Coordinate persistent activity across conversations, events, tools and background processes.

## Candidate responsibilities

- Activity lifecycle and state.
- Event intake and scheduling.
- Objective evaluation.
- Model invocation.
- Context construction.
- Tool execution coordination.
- Persistence and recovery.
- Observability and audit history.

## Design concern

Avoid making the runtime the identity. Elio's durable knowledge and identity should remain portable if the runtime is replaced.

## Open questions

- What does continuous availability mean operationally?
- Which activities can run concurrently?
- How are interrupted tasks resumed?
- What is the minimal runtime worth owning?
