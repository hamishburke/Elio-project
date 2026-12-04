---
    title: Model Abstraction
    type: architecture
    status: proposed
    created: 2026-12-04
    updated: 2026-12-04
    ---

    # Model Abstraction

## Purpose

Allow Elio to use different models without tying its identity or durable state to a particular provider.

## Candidate responsibilities

- Provider and model selection.
- Normalised request/response interface.
- Capability and context-window metadata.
- Cost and latency reporting.
- Failure handling and retries.
- Evaluation across model variants.

## Research concern

Different models may exhibit materially different behaviour. Abstraction should not erase model identity or evaluation metadata.
