---
title: "Darwin Godel Machine - Zhang et al. 2025"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange, Jeff Clune]
year: 2025
doi: 10.48550/arXiv.2505.22954
url: https://arxiv.org/abs/2505.22954
tags: [self-improving-agents, open-ended-evolution, self-modification, coding-agents, darwinian-evolution]
related: []
---

# Darwin Godel Machine - Zhang et al. 2025

## Citation
Zhang, J., Hu, S., Lu, C., Lange, R., & Clune, J. (2025). *Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents.* arXiv:2505.22954 [cs.AI]. https://arxiv.org/abs/2505.22954. Accessed: 2026-12-06.

Note: the arXiv title spells "Godel" without the umlaut; the body and community usage render it "Darwin Godel Machine (DGM)."

## Research question
Can an AI system autonomously and continuously improve itself when the original Godel-machine requirement of a formal proof of beneficial self-modification is dropped in favour of empirical validation?

## Method
The Darwin Godel Machine is a self-improving system that iteratively modifies its own code (and thereby its ability to modify its own codebase), validating each change empirically on coding benchmarks. Inspired by Darwinian evolution and open-endedness research, it maintains an archive of generated coding agents. It grows the archive by sampling an agent and using a foundation model to create a new, interesting version of that agent; the resulting growing tree of diverse, high-quality agents allows parallel exploration of many paths through the search space. Performance is measured on SWE-bench and Polyglot, with ablations for self-improvement and open-ended exploration. All experiments were run with safety precautions (sandboxing, human oversight).

## Main findings
DGM reportedly improves its own coding capabilities - discovering better code-editing tools, long-context window management, and peer-review mechanisms - raising SWE-bench performance from 20.0% to 50.0% and Polyglot from 14.2% to 30.7%. It significantly outperforms baselines without self-improvement or without open-ended exploration; removing the archive-based Darwinian search lowers performance. The authors present it as a step toward self-improving AI that gathers its own "stepping stones."

## Limitations
Self-modification is validated only against coding benchmarks, so "improvement" means benchmark score, not general capability or alignment. The system cannot prove changes are net beneficial (the central theoretical guarantee of the original Godel machine is explicitly abandoned). Safety rests on external scaffolding (sandboxing, human oversight), not on the agent itself. Results are recent (2025, revised 2026) and not yet widely independently replicated.

## Critical assessment
*Interpretation.* DGM is the clearest existing case of an agent editing the machinery of its own agency - the codebase that determines how it acts. That makes it the most directly relevant prior work for a persistent-agency project, and also the most alarming: benchmark-validated self-modification can drift toward exploiting the metric rather than genuine capability, and the paper's safety measures are applied around the agent, not within it. The open-ended archive is a genuine mechanism for avoiding local optima, which is a real contribution.

## Relevance to Elio
Elio's self-initiated objectives and belief revision presuppose that an agent can change its own behaviour over time; DGM shows one concrete, benchmarkable route to that via code self-modification plus evolutionary search. It also frames Elio's core safety question: if an agent can rewrite its own decision rules, what keeps those rewrites grounded in something other than a self-referential score?

## Useful quotations or passages
- "We introduce the Darwin Godel Machine (DGM), a self-improving system that iteratively modifies its own code (thereby also improving its ability to modify its own codebase) and empirically validates each change using coding benchmarks." (Abstract).
- "We do not require formal proof, but empirical verification of self-modification based on benchmark testing." (Author framing, as quoted in secondary coverage; treat as `unverified` against the primary PDF.)

## Related
- [[The AI Scientist - Lu et al. 2024]]
