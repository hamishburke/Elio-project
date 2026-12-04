---
title: Visual Identity
type: resource
status: proposed
created: 2026-12-04
updated: 2026-12-04
tags:
  - visual-identity
---

# Visual Identity

Repository imagery for Elio. These are presentation assets only; they make no claim about the project's research or implementation status.

| File | Size | Use |
|---|---|---|
| `social-preview.png` | 1280 × 640 | GitHub social preview (Settings → General → Social preview) |
| `avatar.png` | 1024 × 1024 | Square avatar/mark; composed to survive GitHub's circular crop |
| `avatar.svg` | vector | Source of the mark |
| `generate.mjs` | — | Reproducible generator for all of the above |

## The figure: accretion rings

The mark is a set of closed contours. Each contour is computed from the one before it plus a small, smooth perturbation; none is drawn from scratch. That process is chosen to echo positions in [[01 - Vision & Philosophy/Research and Design Philosophy]] rather than to illustrate "AI":

- **Continuity with change.** Every state is a revision of the previous state, so the shape is recognisably continuous while differing substantially from where it began (see [[01 - Vision & Philosophy/Identity and Continuity]]).
- **Path dependence.** Early irregularities propagate outward and shape everything after them, as exposure order may shape later interpretation.
- **Preserved history.** Earlier states remain visible rather than being overwritten ("Preserve intellectual history" in [[01 - Vision & Philosophy/Core Principles]]).
- **Activity and inactivity.** Rings arrive in clusters separated by wider intervals: periods of activity, and continuity across the gaps between them.
- **The present state.** Only the outermost contour carries the accent colour; in the social preview it is annotated `now`, and the origin `t₀`, in the manner of a figure plate.

The resemblance to tree rings or contour lines is intended to be read as *a record that accumulates*, not as a biological or geographical claim.

## Palette and type

| Role | Value |
|---|---|
| Paper | `#EEEAE2` |
| Ink | `#1D2024` |
| Secondary ink | `#5B5E62` |
| Accent (present state only) | `#B0452C` |

One typeface throughout: **Literata**, regular weight, roman only. The single family, plain weight and absence of decorative labels (tracked capitals, bullet marks, monospace captions) are deliberate. The type should read like a text, not a launch page.

Literata is open-source (SIL Open Font Licence) and loaded from Google Fonts at render time; no font files are committed.

## Deliberate exclusions

No neural-network diagrams, brains, circuitry, glowing gradients, robots or chat bubbles, and no classical statues, busts or philosopher imagery. The aim is the register of a research notebook or journal plate rather than a product launch.

## Regenerating

From the repository root:

```bash
NODE_PATH=$(npm root -g) node assets/visual-identity/generate.mjs
```

The figure is seeded (`seed: 41`), so output is deterministic. Changing the seed yields a different but equally valid history.

## Notes

- GitHub has no per-repository avatar. `avatar.png` is intended for an owner/organisation profile picture or other places the project needs a square mark.
- The social preview must be uploaded manually in repository settings; committing it does not set it.
