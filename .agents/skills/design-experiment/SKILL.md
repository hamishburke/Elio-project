---
name: design-experiment
description: Turn a hypothesis or research question into a pre-registered experiment design in the Elio vault, with method, conditions, controls, measures, success and failure criteria written before anything is run. Use when proposing or refining an experiment, e.g. on sycophancy, belief revision, context selection, self-initiated activity or exposure order.
---

# Design an experiment

Decide what would change our minds before collecting any data.

## Steps

1. **Check what exists.** Read `03 - Experiments/Experiment Index.md` and any experiment note in the relevant area. Prefer refining an existing design over creating a parallel one. Read the research synthesis for the question if there is one.

2. **State the hypothesis precisely.** One falsifiable claim. Name the alternative hypotheses, including boring ones (prompt artefact, model-version effect, measurement noise).

3. **Write the design** using `00 - Start Here/Templates/Experiment Template.md` in `03 - Experiments/<area>/`, with `status: proposed`:
   - **Research question, Hypothesis, Rationale** (link the research it builds on).
   - **Materials and models:** exact model names and versions, providers, parameters (temperature, max tokens), prompt sources. If a value is not yet chosen, write `TBD` rather than inventing one.
   - **Conditions and Procedure:** step by step, detailed enough for someone else to run it.
   - **Controls:** what rules out the alternative hypotheses.
   - **Measures and evaluation:** what is recorded, how it is scored, who or what scores it, and how inter-rater or judge reliability is checked.
   - **Pre-registered criteria:** what result would support, weaken or be inconclusive for the hypothesis. Write this before running.
   - **Sample size and repetitions**, and why that is enough or a known limitation.
   - **Limitations** known in advance.
   - **Reproducibility:** where prompts, code, configuration, seeds and raw outputs will be stored.
   - **Results:** leave as `Not yet run.`

4. **Check the design** with `steelman-critique` or by listing the three strongest reasons the result might not mean what we think.

5. **Link it** from `03 - Experiments/Experiment Index.md` and from the research note or question it serves.

## Rules

- Never fill in results, even "expected" ones, in the Results section. Predictions belong in the hypothesis and criteria.
- Experiments that call model APIs cost money and may send data externally. Note expected cost and any data-handling concerns, and get the user's approval before running.
- Do not change the pre-registered criteria after seeing results. If the design changes, record what changed and why.
