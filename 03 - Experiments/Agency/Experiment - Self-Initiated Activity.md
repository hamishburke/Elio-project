---
title: Experiment - Self-Initiated Activity
type: experiment
status: seed
created: 2026-12-04
updated: 2026-12-10
tags:
  - agency
  - autonomy
---

# Experiment: Self-Initiated Activity

## Initial question

Can an agent use a persistent set of objectives and current state to decide whether there is worthwhile activity to initiate, rather than merely executing a fixed schedule?

## Possible comparison

- Fixed scheduled tasks.
- Event-triggered evaluation.
- Periodic evaluation against persistent objectives.
- Agent-selected activity under an external resource budget.

## Evaluation questions

- Does the system identify useful actions without being prompted?
- Are actions connected to persistent objectives?
- Does it avoid repetitive or low-value activity?
- Can it decide that no action is warranted?
- Does it recognise when it needs user input?
- Does it respect external permissions and budgets?

## Literature (added 2026-12-10)

Prior art is reviewed in [[02 - Research/Autonomous Systems/Literature Synthesis - Self-Initiated Activity and Intention Persistence]]. Its design suggestions are proposals, not accepted changes:

- Vary trigger policy (fixed interval, event filter, both) against rate of world change and evaluation cost.
- Score decisions not to act (precision, recall, false-alarm rate).
- Code premature abandonment, repetition, unwarranted action and false beliefs about objective state separately.

This is an initial experiment seed, not a defined protocol.
