---
title: What Does Continuous Runtime Mean?
type: question
status: investigating
created: 2026-12-04
updated: 2026-12-06
tags:
  - runtime
  - agency
  - consolidation
---

# What Does Continuous Runtime Mean?

Can an agent be continuously available without continuously generating tokens? What architecture supports event-driven evaluation and persistent objectives?

## Why it matters

[[01 - Vision & Philosophy/Core Principles|Core Principle 8]] states that agency requires more than scheduling: a cron timer is an invocation mechanism, not ongoing existence, yet continuous token generation is wasteful and unnecessary. Defining what happens *between* user conversations determines both runtime cost and how episodic interactions become durable knowledge.

## What do we currently think?

- *Research finding.* [[02 - Research/Memory and Context/Sleep-time Compute - Lin et al. 2025|Sleep-time Compute (Lin et al. 2025)]] demonstrates one concrete operationalisation of idle-period compute: running an asynchronous background consolidation pass ($S(c) \to c'$) off the live user-response path reduces the test-time compute needed for the same accuracy by about $5\times$ on the paper's benchmarks (headline result, §5.1). Separately, gains shrink, and sleep-time compute can lose to test-time reasoning, when queries are less predictable from the context (§5.4). Its research prompt instructs "newest wins" block replacement (Appendix A Fig. 17).
- *Interpretation.* Continuous runtime for Elio should separate at least three distinct idle/event-driven activities rather than lump them into "background thinking":
  1. **Post-session epistemic consolidation:** appending structured provenance claims and dependency links from finished episodic transcripts into the belief base (which our local probe suggests benefits from being decoupled from live conversational persona pressure).
  2. **Event- and objective-triggered evaluation:** waking on external state changes, deadlines or unresolved contradictions to decide whether an active objective warrants action, investigation or waiting.
  3. **Speculative pre-computation:** only worthwhile when an upcoming task/objective is already known or highly predictable ([[02 - Research/Memory and Context/Sleep-time Compute - Lin et al. 2025|Lin et al. 2025, §5.4]]).

## What would help answer it?

- Concrete criteria distinguishing justified self-initiated action from busywork in [[03 - Experiments/Agency/Experiment - Self-Initiated Activity]].
- Cost and governance bounds for background wakeups ([[04 - Architecture/External Governance]]).

## Related

- [[00 - Start Here/Project Overview]]
- [[01 - Vision & Philosophy/Agency and Autonomy]]
- [[02 - Research/Memory and Context/Sleep-time Compute - Lin et al. 2025]]
- [[03 - Experiments/Agency/Experiment - Self-Initiated Activity]]
