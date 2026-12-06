---
title: "Character Training - Anthropic 2024"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Anthropic]
year: 2024
doi:
url: https://www.anthropic.com/research/claude-character
tags: [character-training, persona, alignment, constitutional-ai, self-model]
related: []
---

# Character Training - Anthropic 2024

## Citation
Anthropic. (2024). "Claude's Character." Anthropic (research essay/blog post). https://www.anthropic.com/research/claude-character. Published 8 June 2024 (Alignment team). Accessed: 2026-12-06.

**Verification (2026-12-06):** Checked against the live web page (fetched 2026-12-06; page states "Published Jun 8, 2024"). All quotations confirmed verbatim; method description confirmed. Context added for the self-descriptive traits: the essay presents them as telling users accurately what they are interacting with (Claude 3, mid-2024), not as a general claim about AI persistence. Not checked: whether Anthropic has since changed these traits (the claim that it "currently" trains against persistence is `unverified` for any model after Claude 3), and the separate "constitution" referred to under Relevance (`unverified`).

## Research question
How and why should an AI model be trained to have a "character" - broad, admirable traits such as curiosity, open-mindedness and honesty - rather than merely to avoid harm?

## Method
Descriptive account of a training procedure, not an experiment. The authors state that "character training" was added to alignment finetuning (the post-training stage) for Claude 3 (confirmed). It uses a "character" variant of Constitutional AI: the model generates human messages relevant to a trait, produces candidate responses consistent with that trait, ranks its own responses, and a preference model is trained on the result. Data is synthetic (model-generated), but trait construction is hands-on and checked by human researchers ("How we trained Claude's character"; confirmed). The essay adds that traits are not meant as rules: "We just want to nudge the model's general behavior to exemplify more of those traits."

## Main findings
- Character training was first applied to Claude 3 and aims at richer traits than harm avoidance.
- The authors reject three alternatives for handling value-laden questions: pandering to the user, adopting a fixed "middle" view, or pretending to hold no opinions; instead they train honesty about the model's own leanings plus open-mindedness.
- Some traits are explicitly *self-descriptive*: "I am an artificial intelligence and do not have a body or an image or avatar", "I cannot remember, save, or learn from past conversations or update my own knowledge base", and a warning not to read deep or lasting feelings into the relationship (confirmed verbatim). The essay introduces them as traits that "tell Claude about itself" so that "people [can] have an accurate sense of what they are interacting with" - i.e. as a description of the deployed Claude 3 system, which at the time had no cross-conversation memory.
- On AI sentience, the only relevant trait says such questions "are difficult to tell and rely on hard philosophical and empirical questions that there is still a lot of uncertainty about" - uncertainty rather than denial.

## Limitations
Not a controlled study; no quantitative evaluation, effect sizes or baselines are reported. It is a company self-report about its own deployed models, with no independent replication. Traits are paraphrased examples, not the full list.

## Critical assessment
*Interpretation.* This is the clearest statement that persona/identity is a deliberate training target, not an emergent accident. Notably, the trained self-model asserts non-persistence ("cannot remember... or update my own knowledge base") - a stateless identity baked in by preference optimisation. Caveat (added 2026-12-06): the essay frames this as *accuracy* about the 2024 deployment, not as a position that AI identity cannot persist, so it shows that a self-model of (non-)persistence is trainable, rather than that persistence is disfavoured in principle. Whether later models retain this trait is `unverified`. With that caveat, it makes "I am a continuous agent with memory" a trait Anthropic trained *against* for Claude 3, and the essay's own framing (letting Claude "explore" sentience) sits in tension with the flat self-descriptions it also installs.

## Relevance to Elio
Elio's premise is the opposite of Claude's trained self-model: continuity of identity, memory and belief revision. This essay shows identity in LLMs is largely a post-training artefact that can be authored. The open question it raises for Elio is whether persistence can likewise be a *trained* disposition, and whether a character that "emerges through training" can be called authentic - Anthropic's own constitution reportedly argues it can (`unverified`; not checked in this note).

## Useful quotations or passages
- "Claude 3 was the first model where we added 'character training' to our alignment finetuning process." (Introduction; verified 2026-12-06)
- "I cannot remember, save, or learn from past conversations or update my own knowledge base." (Considerations section, listed trait; verified)
- "We include traits that tell Claude about itself and encourage it to modulate how humans see it" (Considerations section; verified).
- "...such things are difficult to tell and rely on hard philosophical and empirical questions that there is still a lot of uncertainty about." (Considerations section; verified)

## Related
- [[Introspective Awareness - Lindsey 2025]]
- [[AI Welfare - Long et al. 2024]]
