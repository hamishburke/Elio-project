---
name: research-synthesis
description: Synthesise what the Elio vault knows about a research question or area from its literature notes, experiments and research notes. Produces or updates a research note that states the current evidence, contradictions, gaps and implications. Use when asked "what do we know about X", before designing an experiment, or when an area's notes have accumulated without a summary.
---

# Research synthesis

Turn a pile of sources into a position that states how strong the evidence is and where it runs out.

## Steps

1. **Scope the question precisely.** Write it as a single question. If it is broad, split it and synthesise one part.

2. **Gather the vault's evidence.** Read the area's `Research Index.md`, every literature note and experiment linked from it, and search for the question's key terms across all folders. List the sources you are relying on.

3. **Decide whether outside research is needed.** If the vault's evidence is thin, say so. Any new external source must get its own note via `literature-note` before it is used in the synthesis. Do not cite sources that have no note.

4. **Write or update the research note** from `00 - Start Here/Templates/Research Note Template.md` (update the existing canonical note if there is one):
   - **Summary:** the current best answer and how confident it is.
   - **Source claims and evidence:** grouped by claim, each linked to its literature note or experiment, with the strength of support.
   - **Contradictions:** where sources disagree, and plausible reasons (method, model generation, definitions).
   - **Limitations and gaps:** what no source addresses.
   - **Interpretation:** your reading, labelled as such.
   - **Implications for Elio:** which principles, architecture proposals or experiments this affects. Link them.
   - **Open questions:** concrete, ideally testable.

5. **Propagate carefully.** Link the synthesis from the area index and from affected notes. If it undermines an accepted principle or decision, do not edit that note; use `change-proposal`. If it suggests an experiment, hand off to `design-experiment`.

## Rules

- Keep the epistemic categories from `AGENTS.md` distinct. A plausible synthesis is not a finding.
- Preserve disagreement; do not average it away.
- Record when the synthesis was written, since model-behaviour research ages quickly.
