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

**Verification (2026-12-06):** Checked against the full text of arXiv:2305.16291v2 (19 Oct 2023, PDF): Abstract, §1, §3.3 (results, Table 2), §3.4 (ablations), §4 (Limitations), Appendix B.4. One figure corrected (unique items 3.3x, not 3.1x); one quotation corrected; two limitation claims could not be found in the paper and are marked `unverified`. Not checked: v1 wording, project website, code.

## Research question
Can an LLM-powered agent, without gradient-based training or parameter fine-tuning, continuously explore an open-ended world, acquire an ever-growing library of reusable skills, and make novel discoveries autonomously?

## Method
Voyager is an embodied agent in Minecraft built on three components: (1) an automatic curriculum that proposes the next task to maximise exploration given world state and progress; (2) an ever-growing skill library of executable code (JavaScript programs) storing and retrieving temporally extended behaviours; and (3) an iterative prompting mechanism that improves programs using environment feedback, execution errors, and self-verification. It queries GPT-4 as a black box via prompting, so no model weights are modified. Actions are code, chosen because programs are compositional and interpretable. Evaluated against baselines (ReAct, Reflexion, AutoGPT) on item discovery, tech-tree mastery, map coverage, and zero-shot transfer to a new world.

## Main findings
Voyager reportedly obtains 3.3x more unique items (63 unique items within 160 prompting iterations), unlocks tech-tree milestones up to 15.3x faster (wooden level; stone 8.5x), and travels 2.3x longer distances than prior state of the art (Abstract; §3.3) (corrected 2026-12-06: harvest recorded 3.1x; v2 reports 3.3x). Its skill library transfers to a fresh Minecraft world, where it solves all four unseen tasks (3/3 trials each) while ReAct, Reflexion and AutoGPT solve none within 50 prompting iterations; the library also boosts AutoGPT when given to it (§3.3, Table 2). Ablations: replacing the automatic curriculum with a random one cuts discovered items by 93%, and removing self-verification by 73% (§3.4). The authors frame the accumulated code library as "in-context lifelong learning" that compounds capability and alleviates catastrophic forgetting without touching the underlying model.

## Limitations
Evaluation is confined to a single environment (Minecraft) with a high-level, well-documented action API and low-level control primitives supplied in the prompt. The paper's own limitations are GPT-4 cost (15x GPT-3.5), occasional failures of self-verification, and hallucinated tasks or code (e.g. a non-existent "copper sword") (§4). Harvest claims that the library "is held fixed for the zero-shot transfer study rather than grown" and that "old skills may be overwritten" without refactoring could not be found in v2 (`unverified`; appendix examples show versioned skill names such as `smeltFiveRawIronV2`). Human feedback (human as critic or as curriculum) is used in the 3D-building demonstrations, e.g. a Nether Portal and a house (§4, Figure 10) (confirmed).

## Critical assessment
*Interpretation.* Voyager's "lifelong learning" is memory-and-code growth, not weight-level adaptation - a distinction the authors acknowledge when they call it in-context. The strongest evidence is the transfer experiment, but if, as seems likely, the library is reused rather than grown during the test (not stated explicitly in v2), it is more a retrieval demonstration than open-ended self-improvement. The single-domain result and reliance on an external frontier model mean the claims are best read as an agent-architecture contribution rather than evidence of a self-directed agent in the Elio sense.

## Relevance to Elio
Voyager is a clean example of persistent, accumulating state (a skill library) that shapes future behaviour without retraining - directly relevant to how Elio might store and reuse competencies. Its weakness for Elio's purposes is that the curriculum and goals are externally seeded; Voyager does not set or revise its own objectives, only pursues tasks the automatic curriculum proposes.

## Useful quotations or passages
- "Voyager interacts with GPT-4 via blackbox queries, which bypasses the need for model parameter fine-tuning." (Abstract; verified v2).
- "The skills developed by Voyager are temporally extended, interpretable, and compositional, which compounds the agent's abilities rapidly and alleviates catastrophic forgetting." (Abstract; corrected 2026-12-06: harvest had "capability" for "abilities").

## Related
- [[Reflexion - Shinn et al. 2023]]
