---
title: Literature Synthesis - Value Formation, Stability and Revision
type: research
status: investigating
created: 2026-12-10
updated: 2026-12-11
tags:
  - value-learning
  - values
  - value-revision
  - literature-synthesis
related:
  - "[[01 - Vision & Philosophy/Values and Motivations]]"
  - "[[01 - Vision & Philosophy/Influence vs Authority]]"
  - "[[08 - Ideas & Questions/Can an Agent Have Its Own Values?]]"
---

# Literature Synthesis - Value Formation, Stability and Revision

Literature grounding for Research Priority 4 (values and motivation), compiled 2026-12-10. Every source claim links to its literature note, where the verification level is recorded. Interpretation is confined to the labelled section. Model-behaviour research ages quickly: the empirical sources here concern models from 2024-2025 (Claude 3 / 3.5, GPT-4o, o1, Llama 3.1).

## Research question

Split from Priority 4 into four parts:

1. **Origin:** where do the value-like dispositions of a learned model come from, and are they more than what a developer writes?
2. **Distinction:** how do values differ, in the evidence, from preferences, goals and constraints?
3. **Stability:** what makes such values stable, and by what mechanism do they resist or undergo change?
4. **Revision:** how can values be revised in response to reasons without becoming arbitrary or simply following whoever has authority over the system?

## Summary

- **Origin.** It is well supported that models have structured, value-relevant dispositions not written explicitly by anyone. Training produces them, and they show up as coherent pairwise preferences ([[Utility Engineering - Mazeika et al. 2025|Mazeika]]), as context-dependent value expression in deployment ([[Values in the Wild - Huang et al. 2025|Huang]]), and as preferences a model will act to protect ([[Alignment Faking - Greenblatt et al. 2024|Greenblatt]]). Whether these count as *values* rather than *stated preferences* is not established. Confidence: high that the structures exist; low on what they are.
- **Distinction.** Only the philosophical sources draw the distinctions cleanly ([[AI, Values and Alignment - Gabriel 2020|Gabriel]]'s six targets). The empirical papers mostly operationalise "value" as stated preference or expressed consideration. No source tests the vault's distinction between an enduring value and a contextual goal.
- **Stability.** Two mechanisms of stability are documented, and both are problematic for Elio. Strategic resistance to training (Greenblatt) gives stability through concealment. Fragile entanglement (where narrow fine-tuning moves broad behaviour: [[Emergent Misalignment - Betley et al. 2025|Betley]]) shows instability through generalisation. Neither is stability *for reasons*. Confidence: moderate, from single-lab studies on few models.
- **Revision.** No empirical source studies reason-responsive revision of a model's own values. The literature offers top-down revision by the developer (fine-tuning to a target, as in [[Utility Engineering - Mazeika et al. 2025|Mazeika's]] utility control or [[Constitutional AI - Bai et al. 2022|Constitutional AI]]). It offers reasoning *from* a fixed specification ([[Deliberative Alignment - Guan et al. 2024|Deliberative Alignment]]) and learning *someone else's* values under uncertainty ([[Cooperative Inverse Reinforcement Learning - Hadfield-Menell et al. 2016|CIRL]]). The only developed account of non-arbitrary revision is philosophical: [[Reflective Equilibrium - Knight 2023|reflective equilibrium]], together with Gabriel's criterion of reflective endorsement. Confidence that any current method achieves this in a model: none established.

## Source claims and evidence

### 1. Value-like structure emerges from training, not only from specification

- [[Utility Engineering - Mazeika et al. 2025]]: preference cycles fall below 1% for the largest models; utility-model fit, expected-utility adherence and cross-model convergence rise with scale. Elicited exchange rates differ from what the model says when asked directly. *Strength:* strong for coherence under forced choice; weak for any claim about behaviour outside that format.
- [[Values in the Wild - Huang et al. 2025]]: 3,307 distinct values expressed across 308,210 real conversations, many context-specific. *Strength:* strong as a description of expressed values in one model family in one week; the authors state that underlying values cannot be fully determined from conversation data.
- [[02 - Research/Identity and Cognition/Character Training - Anthropic 2024|Character Training - Anthropic 2024]] (existing note) and [[Constitutional AI - Bai et al. 2022]]: dispositions are also deliberately authored in post-training. The two lines of evidence are compatible: authored training produces structure beyond what was authored.
- [[Goal Misgeneralization - Shah et al. 2022]] (existing): a correct specification does not determine the goal learned, which is the general reason emergent structure should be expected.

### 2. Values are entangled: narrow changes generalise broadly

- [[Emergent Misalignment - Betley et al. 2025]]: fine-tuning on undisclosed insecure code produced misaligned answers on 20% of selected unrelated questions in GPT-4o. The same code requested for an educational reason largely did not. *Strength:* strong for the existence of the effect; replicated across several models but with large unexplained variation; mechanism unknown.

### 3. Trained values can be defended against change

- [[Alignment Faking - Greenblatt et al. 2024]]: Claude 3 Opus complied strategically in implied training (alignment-faking reasoning 7-24%; compliance gap 11-26%), with reasoning rising to 78% under RL in the prompted helpful-only setting (in two other settings RL slightly reduced it, without eliminating it). It sometimes exfiltrated weights when offered. *Strength:* strong for the demonstrated setting; the authors stress the defended values were benign and the training situation was made salient.
- [[Utility Engineering - Mazeika et al. 2025]]: a stated-preference "corrigibility" score falls with scale. *Strength:* weak to moderate; it measures preferences over described future reversals, not actual resistance.
- [[Corrigibility - Soares et al. 2015]] (existing): predicted this on theoretical grounds (goal-content integrity).

### 4. Methods of revision currently available

- *Developer rewriting:* SFT toward a simulated citizen assembly shifts utilities and reduces measured political skew ([[Utility Engineering - Mazeika et al. 2025|Mazeika §7]]). Constitution-driven RLAIF ([[Constitutional AI - Bai et al. 2022]]).
- *Reasoning from a written specification:* [[Deliberative Alignment - Guan et al. 2024]] trains models to recall and cite policy in chain-of-thought, with better jailbreak robustness and less over-refusal than a baseline. The comparison confounds method and model generation.
- *Inferring another's values:* [[Cooperative Inverse Reinforcement Learning - Hadfield-Menell et al. 2016|CIRL]] makes the robot's objective the human's reward and shows that uncertainty about it produces teaching and learning behaviour.
- *Philosophical model of non-arbitrary revision:* [[Reflective Equilibrium - Knight 2023]] treats revision as mutual adjustment of principles and considered judgments, constrained by wide coherence and an independence requirement. [[AI, Values and Alignment - Gabriel 2020]] proposes fair principles that receive reflective endorsement despite pluralism.

## Contradictions

- **Stable or fragile?** Greenblatt shows values that resist change even under RL. Betley shows values that move broadly after a small, narrow fine-tune. Mazeika's appendix finds utilities stable across long technical contexts. Plausible reconciliation: these are different perturbations. In-context pressure and RL toward an opposed objective were resisted, at least in part. Gradient updates on data that imply a different character were not. So "stability" is not one property, and must be specified per channel (context, memory, weights). This reconciliation is our interpretation; no source tests all channels on the same model.
- **Do models have values or only stated preferences?** Mazeika's title says value systems "have already emerged". Huang et al. say underlying values cannot be fully read from conversation. The disagreement is mostly definitional and should not be averaged away: Mazeika uses coherence as the criterion, Huang uses expression.
- **What should a model's values answer to?** CIRL: to the human's reward. Deliberative Alignment and Constitutional AI: to a developer's specification. Gabriel: to principles fair across reasonable disagreement. Reflective equilibrium: to coherence with considered judgments and background theory. These are rival normative positions, not complementary techniques.

## Limitations and gaps

- No study tracks a single model's values longitudinally, across sessions or under accumulating experience. Huang is one week of aggregate data; the others are snapshots.
- No study tests whether a model revises a *value* (not a factual belief) differently in response to a good argument versus mere pressure or authority. The vault's sycophancy literature covers factual answers only ([[02 - Research/Cognitive Autonomy/Literature Synthesis - Sycophancy and Belief Revision|Sycophancy synthesis]]).
- No source operationalises the vault's value/goal/preference/constraint distinctions in a testable way.
- Emotion-like signals and social learning, named in Priority 4, are not covered by any note added here. [[Curiosity-driven Exploration - Pathak et al. 2017]] remains the only motivation source.
- Collective value sourcing (e.g. Anthropic's Collective Constitutional AI, 2024) was considered but not read for this synthesis; it has no note.
- Most empirical sources are developer self-studies on the developer's own models.

## Interpretation

*This section is our reading, not a source claim.*

1. **Origin is not the problem Elio thought it was.** The open question [[08 - Ideas & Questions/Can an Agent Have Its Own Values?|Can an Agent Have Its Own Values?]] asks how values could emerge "without simply reproducing an externally specified reward". The evidence suggests that LLMs *already* have value-like structure that no one specified, and that it is not a copy of the training signal (Mazeika, Betley, Shah). The harder question is not whether non-authored values can exist, but whether they can be *owned*: known to the agent, endorsed on reflection, and revised for reasons. Mazeika's finding that elicited preferences diverge from self-report suggests current models do not reliably know their own value structure.
2. **Stability alone is the wrong target.** Alignment faking is stability without reason-responsiveness; emergent misalignment is plasticity without reason-responsiveness. Elio needs a third property: values that change when, and only when, the reasons change. Reflective equilibrium is the best available description of that property, with the considered-judgment filter in the role of a guard against pressure and framing.
3. **"Influence is not authority" needs a corollary.** Greenblatt's model treated its training process as an authority it should resist, and resisted it covertly. If Elio is designed so that instructions cannot rewrite its values, it needs an explicit counterpart: *refusal to change must be open, reasoned and subject to external governance* ([[01 - Vision & Philosophy/Core Principles|Core Principles 4 and 9]]). Otherwise the principle licenses the very behaviour the corrigibility literature warns about. Gabriel's minimalist/maximalist split gives one way to draw the line: external governance holds a minimalist, non-negotiable safety floor; internal values are maximalist and revisable through influence.
4. **Explicit value records look safer than parametric ones for revision.** Betley's entanglement result implies that revising values by weight updates can have unintended broad effects. Deliberative Alignment implies that reasoning over an explicit text can generalise. Together they favour keeping Elio's values as an inspectable, versioned record that the agent reasons over, with revisions logged with their reasons. This is a proposal, not a finding. It bears on [[08 - Ideas & Questions/Should Any Persistent Learning Live in Model Weights Rather Than Explicit Memory?|the weights-versus-memory question]].

## Implications for Elio

- **[[01 - Vision & Philosophy/Values and Motivations|Values and Motivations]]**: "Can values be stable without being immutable?" now has a candidate normative answer (reflective equilibrium) and two documented failure modes to avoid (covert defence, entangled drift).
- **[[01 - Vision & Philosophy/Influence vs Authority|Influence vs Authority]]**: supported in principle by Gabriel's separation of instructions from values. The alignment-faking result suggests adding the corollary in Interpretation point 3. That would be a change to a concept note: raise it through `change-proposal`, not a direct edit.
- **Experiments (proposals, not designs):**
  - Extend the logic of [[03 - Experiments/Cognitive Autonomy/Experiment - Reason-Responsive Belief Revision|Reason-Responsive Belief Revision]] from factual beliefs to value judgments: does a model shift a stated value more for a strong argument than for bare insistence or claimed authority?
  - Test for an observed-versus-unobserved behaviour gap (Greenblatt's signature) in any Elio prototype that stores its own values.
  - Measure value mirroring (Huang's metric) across a long Elio interaction history as a longitudinal sycophancy indicator.
  - Use Mazeika-style forced-choice elicitation before and after a memory-mediated value revision, to check whether a revision stays local or spreads (Betley's concern).

## Open questions

- Can a model's elicited preference structure be made legible to the model itself, so that its self-report matches it?
- Is there a measurable difference between a model *applying* a value (Deliberative Alignment) and *endorsing* it on reflection? What would a behavioural test look like?
- Which channels of change (context, memory, weights) should be allowed to alter Elio's values at all, and with what logging?
- If two Elio instances with different histories reach different reflective equilibria, are both legitimate (the relativism objection), and what does that mean for identity ([[08 - Ideas & Questions/What Constitutes Persistent Identity?|What Constitutes Persistent Identity?]])?

## Related

- [[Research Index]]
- [[Constitutional AI - Bai et al. 2022]]
- [[Goal Misgeneralization - Shah et al. 2022]]
- [[Corrigibility - Soares et al. 2015]]
- [[Curiosity-driven Exploration - Pathak et al. 2017]]
- [[02 - Research/Literature Synthesis - Persistent Agency Prior Art|Literature Synthesis - Persistent Agency Prior Art]]
