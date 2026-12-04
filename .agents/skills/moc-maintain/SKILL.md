---
name: moc-maintain
description: Keep the Elio vault's Maps of Content and index notes (Home, folder and area *Index.md notes) in sync with the notes that actually exist - add missing links, remove links to deleted notes, mark superseded notes and find orphans. Use after creating, moving, archiving or superseding notes, or when asked to tidy navigation.
---

# Maintain Maps of Content

Every durable note should be reachable from `00 - Start Here/Home.md` through index notes.

## Index notes

- `00 - Start Here/Home.md` links to the top-level indexes.
- Each numbered folder has an index (e.g. `02 - Research/Research Index.md`, `03 - Experiments/Experiment Index.md`, `07 - Decisions/Decision Index.md`).
- Research areas have their own `Research Index.md` inside `02 - Research/<area>/`.

## Steps

1. **List notes and links.** For the folder in scope, list all `.md` files and the wiki-links in its index. Find:
   - Notes not linked from their index (orphans).
   - Index entries pointing at missing or moved notes (`python3 scripts/vault_check.py` reports these as broken links).
   - Superseded or abandoned notes still listed as current.

2. **Update the index.**
   - Add orphans under the right heading with a one-line description of what the note is for (not a summary of its conclusions, which would drift).
   - Show status where it matters to a reader (e.g. experiments: proposed / run; decisions: accepted / proposed / superseded).
   - Move superseded entries to a "Superseded" or "History" section with a link to the replacement. Do not remove them.

3. **Create an index only when it earns its place** - when a folder or area has enough notes that navigation is hard. Use `type: navigation`.

4. Run `python3 scripts/vault_check.py` to confirm no broken links.

## Rules

- Indexes link to canonical notes; they do not restate status snapshots or conclusions.
- Keep changes scoped to the indexes you were asked to maintain, to avoid conflicts with concurrent agents.
