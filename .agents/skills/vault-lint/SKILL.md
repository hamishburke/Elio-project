---
name: vault-lint
description: Check the Elio vault's integrity and privacy with scripts/vault_check.py - Private Notes leaks, likely secrets, broken wiki-links, malformed frontmatter, dates, tags and convention drift - then fix the problems that are safe to fix. Use before committing, when reviewing a PR, or when asked to tidy or health-check the vault.
---

# Vault lint

## Run the check

```bash
python3 scripts/vault_check.py
python3 -m unittest discover -s scripts -p "test_*.py" -v
```

Options: `--staged` (pre-commit mode: also scans staged content for secrets and Private Notes paths), `--strict` (warnings become errors), `--quiet` (errors only). Both commands run in the pre-commit hook (`.githooks/pre-commit`) and in CI (`.github/workflows/vault-checks.yml`). For primary-source checks on a literature note, also run `python3 scripts/verify_literature_claims.py "<note.md>" --source "<paper.pdf|html|txt>"`.

## Fixing errors

- **File under `Private Notes/` is tracked or staged:** stop. Unstage it (`git rm --cached -- "<path>"`), do not delete the local file, and tell the user. If it was already pushed, tell the user immediately: the content is public and history rewriting may be needed. Follow `SECURITY.md`.
- **Possible secret:** stop and tell the user. Do not print the secret in your output or commit message. The credential must be treated as compromised and rotated, even if the commit was never pushed. Only a confirmed false positive (e.g. a documented example) may be suppressed, by adding `vault-check: allow-secret` on that line, with the user's agreement.
- **Broken wiki-link:** find the intended target by searching for the note name. Fix the link, or if the target should exist but does not, raise it rather than creating an empty stub. Links into `Private Notes/` are allowed and not checked.
- **Unclosed frontmatter:** fix the `---` delimiters.

## Fixing warnings

Fix warnings in notes you are already changing. Do not mass-edit unrelated notes just to silence warnings: that creates noisy diffs and conflicts with other agents. Some warnings reflect conventions that may need updating rather than notes that need fixing (for example note `type` values in use that `Vault Conventions` does not list); raise those with the user or via `change-proposal`.

## Checks the script cannot do

Also look for, by reading:
- Near-duplicate notes on the same concept (prefer merging via a link and a superseded marker, with the user's agreement).
- Orphan notes not linked from any index or MOC (see `moc-maintain`).
- Status statements copied outside their canonical notes (see `update-current-state`).
- Stale `updated:` dates on notes whose content changed in this branch (`git diff --name-only main...HEAD`).
