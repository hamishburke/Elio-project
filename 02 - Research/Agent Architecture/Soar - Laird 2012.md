---
title: "Soar - Laird 2012"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [John E. Laird]
year: 2012
doi: 10.7551/mitpress/7688.001.0001
url: https://mitpress.mit.edu/9780262122962/the-soar-cognitive-architecture/
tags: [cognitive-architecture, soar, production-systems, memory, learning, planning]
related: []
---

# Soar - Laird 2012

## Citation
Laird, J. E. (2012). *The Soar Cognitive Architecture*. Cambridge, MA: The MIT Press. DOI: 10.7551/mitpress/7688.001.0001. ISBN (hardcover) 978-0-262-12296-2; ISBN (electronic) 978-0-262-30114-5. https://mitpress.mit.edu/9780262122962/the-soar-cognitive-architecture/. Accessed: 2026-12-06.

**Verification (2026-12-06):** The book's full text was not accessible (MIT Press page returned 403). Checked instead: (a) the publisher description as deposited with Crossref for DOI 10.7551/mitpress/7688.001.0001 (published 2012-04-13; electronic ISBN 978-0-262-30114-5), which confirms both quotations, the list of new components and the requirements-and-evaluation structure; (b) Laird's own later overview, *Introduction to the Soar Cognitive Architecture* (arXiv:2205.03854, 2022), which describes decision making, impasses and substates, chunking, reinforcement learning, semantic and episodic memory for Soar 9.6 and cites the 2012 book as the in-depth reference. **Still `unverified`:** that the book organises its account around the Problem-Space Computational Model (PSCM), its chapter structure, and the Limitations claims about evaluation tasks (these are the harvest's characterisation, not checked against the text).

## Research question
What computational structures are necessary to support an agent with human-level cognitive abilities, and how well does the Soar architecture instantiate them? The book presents Soar both as a theory of the required structures and as a software system for building agents.

## Method
Monograph / architecture specification and evaluation. Laird lays out requirements for general cognitive architectures (confirmed from the publisher description), then presents the Problem-Space Computational Model (PSCM) as Soar's core (`unverified` - not found in the sources checked), describes how Soar implements it, and works through component mechanisms: impasses and substates for complex reasoning, chunking (learning from impasse resolution), reinforcement learning for tuning procedural knowledge, and the added memories (semantic, episodic), mental imagery, and an appraisal-based emotion model. The book demonstrates individual components, components working in combination, and real-world applications, then evaluates Soar against the stated requirements. Soar's lineage traces to the 1987 Laird, Newell & Rosenbloom work; this book is the current-version reference.

## Main findings
Soar is presented as a general architecture integrating knowledge-intensive reasoning, reactive execution, hierarchical reasoning, planning, and learning from experience. Key mechanisms: all behaviour is problem-space search; when the current operator cannot be selected, an *impasse* arises and a *substate* is created, making reasoning recursive; *chunking* compiles the results of impasse resolution into new rules, giving a general learning mechanism. (Impasse/substate and chunking corroborated by Laird 2022, §§3-4: "when the available knowledge is insufficient to make a decision or apply an operator, an impasse arises"; not checked against the 2012 text.) The 2012 version adds "reinforcement learning, semantic memory, episodic memory, mental imagery, and an appraisal-based model of emotion" (publisher description; confirmed), positioning Soar against Newell's *Unified Theories of Cognition* programme. The book argues Soar meets its requirements while acknowledging remaining gaps.

## Limitations
Soar is a symbolic/production-system architecture; it assumes hand-specified problem spaces and knowledge rather than learning them from raw perception, and it was not designed for the language-native, web-scale grounding that LLM agents exploit. The "requirements" against which Soar is evaluated are the author's own, so the evaluation is somewhat self-referential. Much of the empirical support comes from tasks engineered for the architecture. Only the publisher description and a later overview by the same author were checked on 2026-12-06; the table of contents and full text were not, so component details are at moderate confidence.

## Critical assessment
*Interpretation.* Soar is the canonical demonstration that a general architecture can be specified, implemented, and made to learn through a single elegant mechanism (impasse, then substate, then chunk). Its lessons for LLM agents are structural rather than directly transferable: recursive subgoaling, a uniform problem-space substrate, and experience-driven rule compilation. Its limitation is the classical one - knowledge must largely be given, and symbol grounding is assumed. CoALA explicitly cites Soar as an ancestor whose control ideas may transfer to LLMs.

## Useful quotations or passages
- "Soar is a general cognitive architecture that integrates knowledge-intensive reasoning, reactive execution, hierarchical reasoning, planning, and learning from experience, with the goal of creating a general computational system that has the same cognitive abilities as humans." (Publisher description, via Crossref metadata; verified 2026-12-06; the description opens "In development for thirty years, Soar is...").
- "Soar is both a software system for agent development and a theory of what computational structures are necessary to support human-level agents." (Publisher description; verified 2026-12-06).

## Related
- [[CoALA - Sumers et al. 2023]]
- [[ACT-R - Anderson et al. 2004]]
- [[CLARION - Sun 2016]]
