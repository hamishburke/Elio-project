---
name: private-context
description: Handle personal, sensitive or embarrassing context in the Elio vault - record it candidly in the Git-ignored Private Notes folder and leave only a non-sensitive summary and link in public notes. Use whenever a task involves information about the user's life, health, relationships, work, finances, environment or other details that should not be in the public repository.
---

# Private context

This repository is **public**. `Private Notes/` is Git-ignored and exists only on the user's machine. The full rules are in `AGENTS.md#Personal and private context`; this skill is the procedure.

## Decide whether it is private

Treat as private by default: personal circumstances, health, relationships, identifiable third parties, employer or client details, finances, location, personal devices and accounts, and anything the user describes as personal or would plausibly not want published. When unsure, keep it private and ask.

**Secrets are different.** Credentials, API keys, tokens and recovery codes do not go in `Private Notes/` either. Git-ignore is not encryption. Tell the user to keep them in a password manager or secret store.

## Steps

1. **Check that the folder is ignored.** `git check-ignore -v "Private Notes/x.md"` must report the `.gitignore` rule. If it does not, stop and tell the user.

2. **Check whether the private folder is present.** In a cloud or fresh-clone session it will not exist and must not be created as tracked content. If you cannot write locally-only files that will persist, give the user the text to add themselves, or ask how they want it handled. Do not put it in a tracked file "temporarily".

3. **Find or create the right private note.** One note per coherent subject with a descriptive filename and headings, e.g. `Private Notes/Personal Runtime Environment.md`. Update an existing note rather than scattering fragments.

4. **Write it candidly.** Preserve what was said and the circumstances. Mark which parts are the user's direct report, which are observations and which are interpretations. Keep uncertainty. Do not soften or distort to make it more comfortable. Date updates.

5. **Link from the public note.** Keep only the minimal, non-sensitive summary needed for the public note to make sense, and link with an Obsidian link to the heading, e.g. `[[Private Notes/Personal Runtime Environment#Correction on project implementation status]]`. The link itself should not reveal sensitive detail through its file or heading name.

6. **Check before committing.** `git status` must not show anything under `Private Notes/`. Run `python3 scripts/vault_check.py --staged`.

## Never

- Copy private material into tracked notes, commit messages, PR descriptions, issue comments, logs or end-of-task reports, unless the user explicitly asks.
- Send private material to external services (web searches, APIs, other tools) without the user's explicit approval.
