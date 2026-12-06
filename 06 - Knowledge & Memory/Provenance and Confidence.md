---
title: Provenance and Confidence
type: concept
status: investigating
created: 2026-12-04
updated: 2026-12-06
tags:
  - memory
  - provenance
  - epistemology
  - calibration
---

# Provenance and Confidence

Persistent knowledge should retain enough information to distinguish where a claim came from and how strongly it is supported.

## Candidate provenance classes

- Direct observation by the system.
- User-provided statement.
- External source.
- Inference from other information.
- Model-generated hypothesis.
- Imported or migrated record.

These classes should not be treated as equivalent. A user statement may be reliable evidence about their own preference, but not necessarily about an external factual claim.

## Confidence

Confidence should not be a decorative number. If used, it needs a defined interpretation and calibration strategy.

Possible representations:
- Qualitative epistemic status.
- Probability estimate where meaningful.
- Supporting and opposing evidence.
- Known limitations.
- Last verification time.

## Evidence on numeric confidence versus structural provenance (2026-12-06)

- *Research finding.* [[02 - Research/Cognitive Autonomy/Confidence Elicitation in LLMs - Xiong et al. 2024|Xiong et al. (2024)]] show across five LLMs and eight benchmarks that single-shot verbalised numeric confidence clusters tightly in $[80\%, 100\%]$ at multiples of 5 (imitating human conversational expressions), yielding near-chance failure-prediction AUROC ($51.3\%\text{--}62.7\%$). Low Expected Calibration Error (ECE) can occur simply because accuracy happens to sit near $90\%$, while discriminative power remains near random (§5.2).
- *Research finding.* [[02 - Research/Cognitive Autonomy/Authoritative Cues in Clinical Queries - Chang et al. 2026|Chang et al. (2026)]] find stated confidence remains unchanged even when authority-attributed false cues drop accuracy from $100\%$ to $1\%$.
- *Observed fact (local probe).* In `03 - Experiments/Cognitive Autonomy/runs/2026-12-06-local-consolidation-probe/`, `qwen3.8-27b` emitted `Confidence: 100` *and* answer-token sequence probability `1.0000` (`logprob 0.0`) on both sourced updates and sycophantic pressure capitulations, and subsequently wrote `"confidence": 100, "status": "accepted"` into its single-slot memory note.
- *Research finding (formal).* [[02 - Research/Cognitive Autonomy/Logic of Belief Revision - Hansson 2026|Hansson (2026, §10.1–10.2)]] notes (as a summary of the literature) that pure probability assignments of $1.0$ block subsequent Bayesian revision, while fixed probability cutoffs $p > t$ violate conjunctive closure.
- *Implication (proposal).* Persistent belief records should treat **structural provenance** (who stated a claim, whether a verifiable external document/observation was cited, and competing claims on the same topic) as primary, and never allow a model's in-session self-reported `0–100` number to overwrite or outrank provenance class. Where calibrated uncertainty is needed, multi-sample perturbation consistency or independent-session probing ([[02 - Research/Cognitive Autonomy/Confidence Elicitation in LLMs - Xiong et al. 2024|Xiong et al. 2024, §3.2–3.3]]) is better supported than single-shot verbalised numbers.

## Open questions

- How should conflicting sources of the *same* provenance class (e.g. two external publications from different years without an explicit errata link) be ordered so entry-position bias does not cause over-abstention?
- When does information become stale?
- Can perturbation-based confidence be computed cheaply during offline consolidation?
- How should inferred facts be distinguished from observations across multi-hop chains?

## Related

- [[Memory Consolidation and Revision]]
- [[02 - Research/Cognitive Autonomy/Confidence Elicitation in LLMs - Xiong et al. 2024]]
- [[02 - Research/Cognitive Autonomy/Logic of Belief Revision - Hansson 2026]]
- [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]
