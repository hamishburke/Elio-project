---
title: "CoALA - Sumers et al. 2023"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Theodore R. Sumers, Shunyu Yao, Karthik Narasimhan, Thomas L. Griffiths]
year: 2023
doi: 10.48550/arXiv.2309.02427
url: https://arxiv.org/abs/2309.02427
tags: [cognitive-architecture, llm-agents, memory, decision-making, framework]
related: []
---

# CoALA - Sumers et al. 2023

## Citation
Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023). Cognitive Architectures for Language Agents. arXiv:2309.02427 [cs.AI] (v3, 15 Mar 2024, is the TMLR camera-ready version; also published in *Transactions on Machine Learning Research*, 2024). DOI: 10.48550/arXiv.2309.02427. https://arxiv.org/abs/2309.02427. Accessed: 2026-12-06.

**Verification (2026-12-06):** Checked against the full text of arXiv:2309.02427v3 (15 Mar 2024, PDF; header "Published in Transactions on Machine Learning Research (02/2024)"): Abstract, §1, §2 (incl. the Soar figure), §4-§6. Framework description and all quotations confirmed; one quotation's location corrected. Two limitation claims could not be confirmed from the paper and are marked `unverified`. Not checked: the OpenReview discussion.

## Research question
How can the design of LLM-based "language agents" be organized and guided by the older traditions of production systems and cognitive architectures? The authors ask whether the conceptual vocabulary of classical architectures can give a common framework for comparing today's heterogeneous agents and for charting future directions.

## Method
Conceptual/framework paper, not an empirical study. The authors (1) review production systems and cognitive architectures historically; (2) argue an analogy between production rules and LLMs (both define a distribution over modifications to a symbolic/textual state); (3) propose CoALA, a blueprint for a language agent organized along three dimensions: information storage (working memory plus long-term episodic, semantic, and procedural memory), action space (internal actions over memory vs. external grounding actions), and a decision-making loop that interleaves planning and execution; and (4) apply the framework to retrospectively survey and categorize a large body of recent agent work, then to identify underexplored directions.

## Main findings
CoALA describes an agent as a decision-making loop selecting actions from a structured action space to read/write modular memories or interact with the environment. The authors claim the framework "can neatly express a large body of existing agents and identify underexplored directions" (§1; v3 adds "to develop new ones"). They argue today's cognitive language agents recapitulate classical architecture ideas (memory modules, control flow) but lack shared terminology, making comparison and clean design difficult. They propose that controls from cognitive architectures "might be equally applicable to transform LLMs into language agents" (§1), and flag open questions (e.g., "LLMs vs VLMs: should reasoning be language-only or multimodal?", §7) (confirmed).

## Limitations
CoALA is a descriptive lens rather than a validated theory; it makes no quantitative predictions, and the authors describe it as "a blueprint to structure such agents" (§1; the further gloss "rather than a procedure for picking an architecture" is the harvest's, `unverified` as an author statement). The survey of agents is illustrative, not exhaustive or systematic. The harvest's claim that multimodality "was added only after reviewer pressure" is not supported by the paper text (`unverified`; would need the OpenReview record). The framework's categories are broad enough that almost any agent can be mapped onto them, which limits falsifiability.

## Critical assessment
*Interpretation.* CoALA's value is taxonomic: it imports a mature vocabulary (working/episodic/semantic/procedural memory; internal vs. external actions) that has become near-canonical in LLM-agent papers. Its weakness is that the framework is generative only at a high level - it does not say which memory configuration or control policy works, nor does it engage the classical architectures' commitment to mechanistic, measurable prediction. It is best read as a shared language for describing agents, and as evidence that the field has converged on architecture-as-organizing-principle rather than architecture-as-testable-theory.

## Relevance to Elio
Directly foundational. Elio's concerns - continuous identity, memory, and self-initiated objectives - map onto CoALA's memory taxonomy and action space. CoALA provides the reference vocabulary Elio should use to position its own components (working vs. long-term memory, internal deliberation vs. external action), and its "prospective directions" section is a checklist of the design space Elio is exploring. Note that CoALA itself says nothing about persistent identity or belief revision - the gaps Elio targets.

## Useful quotations or passages
- "CoALA describes a language agent with modular memory components, a structured action space to interact with internal memory and external environments, and a generalized decision-making process to choose actions." (Abstract; verified v3).
- "We suggest a meaningful analogy between production systems and LLMs: just as productions indicate possible ways to modify strings, LLMs define a distribution over changes or additions to text." (Section 1, Introduction - corrected 2026-12-06 from "Section 2"; verified v3).

## Related
- [[Soar - Laird 2012]]
- [[ACT-R - Anderson et al. 2004]]
- [[CLARION - Sun 2016]]
