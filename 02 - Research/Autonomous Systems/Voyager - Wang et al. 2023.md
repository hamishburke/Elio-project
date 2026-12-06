---
title: "Voyager - Wang et al. 2023"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Guanzhi Wang, Yuqi Xie, Yunfan Jiang, Ajay Mandlekar, Chaowei Xiao, Yuke Zhu, Linxi Fan, Anima Anandkumar]
year: 2023
doi: 10.48550/arXiv.2305.16291
url: https://arxiv.org/abs/2305.16291
tags: [autonomous-agents, llm-agents, lifelong-learning, embodied-agents, skill-library]
related: []
---

# Voyager - Wang et al. 2023

## Citation
Wang, G., Xie, Y., Jiang, Y., Mandlekar, A., Xiao, C., Zhu, Y., Fan, L., & Anandkumar, A. (2023). *Voyager: An Open-Ended Embodied Agent with Large Language Models.* arXiv:2305.16291 [cs.AI]. https://arxiv.org/abs/2305.16291. Accessed: 2026-12-06.

## Research question
Can an LLM-powered agent, without gradient-based training or parameter fine-tuning, continuously explore an open-ended world, acquire an ever-growing library of reusable skills, and make novel discoveries autonomously?

## Method
Voyager is an embodied agent in Minecraft built on three components: (1) an automatic curriculum that proposes the next task to maximise exploration given world state and progress; (2) an ever-growing skill library of executable code (JavaScript programs) storing and retrieving temporally extended behaviours; and (3) an iterative prompting mechanism that improves programs using environment feedback, execution errors, and self-verification. It queries GPT-4 as a black box via prompting, so no model weights are modified. Actions are code, chosen because programs are compositional and interpretable. Evaluated against baselines (ReAct, Reflexion, AutoGPT) on item discovery, tech-tree mastery, map coverage, and zero-shot transfer to a new world.

## Main findings
Voyager reportedly obtains 3.1x more unique items, unlocks tech-tree milestones up to 15.3x faster, and travels 2.3x longer distances than prior state of the art. Its skill library transfers to a fresh Minecraft world, where it solves novel tasks from scratch while baselines struggle to generalise. The authors frame the accumulated code library as "in-context lifelong learning" that compounds capability and alleviates catastrophic forgetting without touching the underlying model.

## Limitations
Evaluation is confined to a single environment (Minecraft) with a high-level, well-documented action API and low-level control primitives supplied in the prompt. The skill library is held fixed for the zero-shot transfer study rather than grown, and the agent does not perform explicit code refactoring (old skills may be overwritten). Human-authored curriculum and critic guidance appear in some demonstrations (e.g. a Nether portal and house build).

## Critical assessment
*Interpretation.* Voyager's "lifelong learning" is memory-and-code growth, not weight-level adaptation - a distinction the authors acknowledge when they call it in-context. The strongest evidence is the transfer experiment, but its fixed library makes it more a retrieval demonstration than open-ended self-improvement. The single-domain result and reliance on an external frontier model mean the claims are best read as an agent-architecture contribution rather than evidence of a self-directed agent in the Elio sense.

## Relevance to Elio
Voyager is a clean example of persistent, accumulating state (a skill library) that shapes future behaviour without retraining - directly relevant to how Elio might store and reuse competencies. Its weakness for Elio's purposes is that the curriculum and goals are externally seeded; Voyager does not set or revise its own objectives, only pursues tasks the automatic curriculum proposes.

## Useful quotations or passages
- "Voyager interacts with GPT-4 via blackbox queries, which bypasses the need for model parameter fine-tuning." (Abstract).
- "The skills developed by Voyager are temporally extended, interpretable, and compositional, which compounds the agent's capability rapidly and alleviates catastrophic forgetting." (Abstract).

## Related
- [[Reflexion - Shinn et al. 2023]]
