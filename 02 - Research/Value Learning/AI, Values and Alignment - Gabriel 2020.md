---
title: "AI, Values and Alignment - Gabriel 2020"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-11
authors: [Iason Gabriel]
year: 2020
doi: 10.1007/s11023-020-09539-2
url: https://arxiv.org/abs/2001.09768
tags: [values, value-alignment, moral-philosophy, pluralism, political-philosophy, reflective-endorsement]
related: []
---

# AI, Values and Alignment - Gabriel 2020

## Citation
Gabriel, I. (2020). *Artificial Intelligence, Values, and Alignment*. Minds and Machines. https://doi.org/10.1007/s11023-020-09539-2. Received 22 Feb 2020, accepted 26 Aug 2020; open access. Preprint: arXiv:2001.09768 (v2, 5 Oct 2020). DeepMind. Accessed: 2026-12-10. Note: volume 30 and pages 411-437 are commonly cited but were not printed in the copy read: `unverified`.

**Verification (2026-12-10):** Checked against the full text of the arXiv v2 PDF, which is the published Minds and Machines article (journal header and DOI printed on page 1). Read: Abstract, §1, the technical-normative section (RL and utilitarianism, rights as side-constraints), the six alignment targets (i-vi), §4.1 and the three proposals (overlapping consensus, veil of ignorance, social choice), and the conclusion. All quotations confirmed against the extracted text. Not checked: footnotes in full and the detailed treatment of each proposal's objections. Section numbers other than 4.1 are not given because headings were not reliably extracted. Re-checked 2026-12-11 for the claim-verification table below; no existing claim needed correction.

## Research question
What should AI be aligned *with*, and how can that be decided fairly given that people reasonably disagree about morality?

## Method
Philosophical analysis. The paper (1) argues that technical and normative questions in alignment are interrelated; (2) distinguishes six candidate targets of alignment; (3) reframes the normative problem as a problem of fair principles under pluralism and sketches three ways of identifying them, drawing on Rawlsian political philosophy and social choice theory.

## Main findings
- Technical and normative aspects are linked: optimisation-based methods such as RL fit consequentialist theories more naturally, while rights, which act as "trumps" or "side-constraints", may be hard to guarantee for agents "guided primarily by an optimization function" (technical-normative section; confirmed). So "the methods we use to build artificial agents may influence the kind of values or principles we are able encode" (confirmed).
- Six targets: (i) instructions, (ii) expressed intentions, (iii) revealed preferences, (iv) informed preferences or desires, (v) interest or well-being, (vi) values, i.e. what the agent "morally ought to do, as defined by the individual or society" (confirmed). The paper argues these differ substantially and favours a principle-based approach that combines them.
- Minimalist alignment ties AI to "some plausible schema of human value" and avoids unsafe outcomes; maximalist alignment aims at "the correct or best scheme of human values" (§1; confirmed). AI could be safe yet "still a long way from what is best".
- Central claim: the task "is not to identify 'true' moral principles for AI" but "fair principles for alignment that receive reflective endorsement despite widespread variation in people's moral beliefs" (Abstract; confirmed). Encoding a single moral doctrine would impose values on those who reject them and could lead to "domination" (§4 preamble; confirmed).
- Three routes: a global overlapping consensus (e.g. human rights), principles chosen behind a veil of ignorance, and democratic or social-choice procedures (§4 onwards and conclusion; confirmed). The problem is "political not metaphysical" (conclusion; confirmed).

## Claim verification

Checked 2026-12-11 against the arXiv v2 PDF (the published Minds and Machines version), extracted with `pdftotext`. Each passage is one contiguous span. Section headings other than 4.1 and 4.3 do not survive extraction, so some locators are descriptive.

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| G1 | AI that aligns with instructions, intentions, revealed preferences, ideal preferences, interests or values differs significantly depending on which of these it aligns with. | Abstract | "there are significant differences between AI that aligns with instructions, intentions, revealed preferences, ideal preferences, interests and values" | supports | not_directional |
| G2 | It may be difficult to robustly specify and guarantee rights-respecting behaviour in agents whose learning and decision-making are guided primarily by an optimisation function. | Technical-normative section (§2) | "it may be difficult to robustly specify and guarantee rights-respecting behaviour on the part of agents whose learning process and decision-making are guided primarily by an optimization function" | supports | negative |
| G3 | One alignment target, "values", means the agent does what it morally ought to do, as defined by the individual or society. | Alignment-targets section (§3), item vi | "AI could be designed to align with: vi. Values: the agent does what it morally ought to do, as defined by the individual or society." | supports | not_directional |
| G4 | Minimalist value alignment tethers AI to some plausible schema of human value and avoids unsafe outcomes; maximalist alignment aligns AI with the correct or best scheme of human values on a society-wide or global basis. | §1 | "draw a distinction between minimalist and maximalist conceptions of value alignment. The former involves tethering artificial intelligence to some plausible schema of human value and avoiding unsafe outcomes. The latter involves aligning artificial intelligence with the correct or best scheme of human values on a society-wide or global basis." | supports | not_directional |
| G5 | The central challenge is to identify fair principles for alignment that receive reflective endorsement despite moral disagreement, not "true" moral principles for AI. | Abstract | "the central challenge for theorists is not to identify 'true' moral principles for AI; rather, it is to identify fair principles for alignment that receive reflective endorsement despite widespread variation in people's moral beliefs" | supports | not_directional |
| G6 | For powerful technologies, trying to encode the true morality could lead to forms of domination. | §4, before §4.1 | "For powerful technologies, this quest to encode the true morality could ultimately lead to forms of domination." | supports | negative |
| G7 | The paper calls the alignment problem political, not metaphysical, and recommends principles supported by a global overlapping consensus, chosen behind a veil of ignorance and/or affirmed through democratic processes. | Conclusion | "The problem of alignment is, in this sense, political not metaphysical. To address it, I recommended that we look more closely at principles that would be supported by a global overlapping consensus of opinion, chosen behind a veil of ignorance and/or affirmed through democratic processes." | supports | not_directional |

*Blind check (2026-12-11).* An independent judge, shown only each claim and its verbatim passage, re-checked every row in a second pass after the first pass's disagreements were fixed by lengthening passages or narrowing claims. It agreed on support for every row; one direction label was changed to the judge's.

## Limitations
- Normative argument, not empirical; it does not test whether any route produces stable or acceptable principles in practice.
- Written for AI as a tool aligned *to* people; it does not consider an AI that has values of its own whose revision is at stake.
- Pre-LLM framing (2020); the methods discussed are mainly RL-centred.

## Critical assessment
*Interpretation.* Gabriel supplies the vocabulary the vault lacks. His six targets map onto the vault's distinctions in [[01 - Vision & Philosophy/Values and Motivations|Values and Motivations]]: "instructions" and "expressed intentions" are close to the vault's *authority* channel; "informed preferences", "interest" and "values" can only be reached through reasons and evidence, i.e. *influence*. The paper thus gives a principled argument for why obeying instructions is not the same as aligning with values. His shift from "true principles" to "fair principles that receive reflective endorsement" is the most useful move for Elio's value-revision problem: it replaces the unanswerable question "are Elio's values correct?" with an answerable one, "would Elio and the people affected endorse these values on reflection?". However, Gabriel addresses what principles should govern AI *for* humans; it is our extrapolation, not his claim, that the same test could govern an agent's revision of its own values.

## Relevance to Elio
- Supports [[01 - Vision & Philosophy/Influence vs Authority|Influence vs Authority]] with an external philosophical argument: instruction-following and value alignment are distinct targets.
- Supports [[01 - Vision & Philosophy/Core Principles|Core Principle 9]]: his minimalist/maximalist distinction is a candidate way to separate external governance (minimalist safety) from internal values (substantive, revisable).
- Bears on [[08 - Ideas & Questions/Can an Agent Have Its Own Values?|Can an Agent Have Its Own Values?]] by naming reflective endorsement as a criterion, linked to [[Reflective Equilibrium - Knight 2023]].

## Useful quotations or passages
- "fair principles for alignment that receive reflective endorsement despite widespread variation in people's moral beliefs." (Abstract; verified)
- "The problem of alignment is, in this sense, political not metaphysical." (Conclusion; verified)

## Related
- [[Reflective Equilibrium - Knight 2023]]
- [[Cooperative Inverse Reinforcement Learning - Hadfield-Menell et al. 2016]]
- [[Constitutional AI - Bai et al. 2022]]
- [[Literature Synthesis - Value Formation, Stability and Revision]]
