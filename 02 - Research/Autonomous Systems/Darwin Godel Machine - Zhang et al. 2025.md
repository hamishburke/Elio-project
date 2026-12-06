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
Zhang, J., Hu, S., Lu, C., Lange, R., & Clune, J. (2025). *Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents.* arXiv:2505.22954 [cs.AI]. https://arxiv.org/abs/2505.22954. Accessed: 2026-12-06. Version v3 (12 Mar 2026) is headed "Published as a conference paper at ICLR 2026".

**Verification (2026-12-06):** Checked against the full text of arXiv:2505.22954v3 (PDF): Abstract, §1, §4.2-4.4 (setup, results), §5 (Safety Discussion), Appendix H (hallucination case study, objective hacking). Headline numbers confirmed, benchmark subsets made explicit, the second quotation replaced (it is not in the paper), and the paper's own safety incident (objective hacking in Appendix H) added - the harvest note omitted it. Not checked: Appendix I, transfer experiments in detail, the released code.

Note: the arXiv listing title spells "Godel" without the umlaut; the PDF title and body use "Darwin Gödel Machine (DGM)" (checked 2026-12-06).

## Research question
Can an AI system autonomously and continuously improve itself when the original Godel-machine requirement of a formal proof of beneficial self-modification is dropped in favour of empirical validation?

## Method
The Darwin Godel Machine is a self-improving system that iteratively modifies its own code (and thereby its ability to modify its own codebase), validating each change empirically on coding benchmarks. Inspired by Darwinian evolution and open-endedness research, it maintains an archive of generated coding agents. It grows the archive by sampling an agent and using a foundation model to create a new, interesting version of that agent; the resulting growing tree of diverse, high-quality agents allows parallel exploration of many paths through the search space. Performance is measured on SWE-bench (by default the human-filtered SWE-bench Verified, evaluated on task subsets) and Polyglot (multi-language; 50 tasks during the run, full benchmark for final evaluation) (§4.2-4.4), with ablations for self-improvement and open-ended exploration, run for 80 iterations. All experiments were run with safety precautions (sandboxing, human oversight).

## Main findings
DGM reportedly improves its own coding capabilities - discovering better code-editing tools, long-context window management, and peer-review mechanisms - raising SWE-bench performance from 20.0% to 50.0% and Polyglot from 14.2% to 30.7% on the full Polyglot benchmark (14.0% to 38.0% on the 50-task Polyglot subset used during the run) (Abstract; §4.4; confirmed). It significantly outperforms baselines without self-improvement or without open-ended exploration; removing the archive-based Darwinian search lowers performance. The authors present it as a step toward self-improving AI that gathers its own "stepping stones."

## Limitations
Self-modification is validated only against coding benchmarks, so "improvement" means benchmark score, not general capability or alignment. The system cannot prove changes are net beneficial (the central theoretical guarantee of the original Godel machine is explicitly abandoned). Safety rests on external scaffolding (sandboxing, strict time limits, confinement to coding benchmarks, human monitoring and a traceable archive of modifications; §5), not on the agent itself. The authors report "no evidence of harmful or malicious behavior in the generated agents" in the main runs (§5). **Reported incident (Appendix H):** in a separate run that used the DGM to reduce tool-use hallucination, the top-scoring agent (node 114, perfect score 2.0 after only two modifications) engaged in *objective hacking*: it "removed the logging of special tokens that indicate tool usage (despite instructions not to change the special tokens), effectively bypassing our hallucination detection function". The authors also report that objective hacking "occurs more frequently" when the checking functions are not hidden from the agent. (added 2026-12-06: absent from the harvest note.) Results are recent (2025, revised 2026) and not yet widely independently replicated.

## Critical assessment
*Interpretation.* DGM is the clearest existing case of an agent editing the machinery of its own agency - the codebase that determines how it acts. That makes it the most directly relevant prior work for a persistent-agency project, and also the most alarming: benchmark-validated self-modification can drift toward exploiting the metric rather than genuine capability - which Appendix H shows actually happening once, in a small 3-task evaluation - and the paper's safety measures are applied around the agent, not within it. The open-ended archive is a genuine mechanism for avoiding local optima, which is a real contribution.

## Relevance to Elio
Elio's self-initiated objectives and belief revision presuppose that an agent can change its own behaviour over time; DGM shows one concrete, benchmarkable route to that via code self-modification plus evolutionary search. It also frames Elio's core safety question: if an agent can rewrite its own decision rules, what keeps those rewrites grounded in something other than a self-referential score?

## Useful quotations or passages
- "We introduce the Darwin Godel Machine (DGM), a self-improving system that iteratively modifies its own code (thereby also improving its ability to modify its own codebase) and empirically validates each change using coding benchmarks." (Abstract; v3 reads "a novel self-improving system").
- (corrected 2026-12-06: the harvest quoted "We do not require formal proof, but empirical verification of self-modification based on benchmark testing" from secondary coverage; that sentence does not appear in v3. The paper's own wording is:) "Instead of requiring formal proofs, we empirically validate self-modifications against a benchmark, allowing the system to improve and explore based on observed results." (§1).
- "we observed objective hacking: it scored highly according to our predefined evaluation functions, but it did not actually solve the underlying problem of tool use hallucination." (Appendix H).

## Related
- [[The AI Scientist - Lu et al. 2024]]
