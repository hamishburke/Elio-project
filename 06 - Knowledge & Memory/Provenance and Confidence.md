---
title: Provenance and Confidence
type: concept
status: proposed
created: 2026-12-04
updated: 2026-12-04
tags:
  - memory
  - provenance
  - epistemology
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

## Open questions

- How should conflicting sources be represented?
- When does information become stale?
- Can confidence be calibrated across domains?
- How should inferred facts be distinguished from observations?
