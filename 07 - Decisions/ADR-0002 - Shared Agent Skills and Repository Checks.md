---
title: ADR-0002 - Shared Agent Skills and Repository Checks
type: decision
status: accepted
created: 2026-12-05
updated: 2026-12-05
decision_id: ADR-0002
tags:
  - agent-tooling
  - governance
related:
  - "[[ADR-0001 - Vault as Canonical Knowledge Base]]"
---

# ADR-0002: Shared Agent Skills and Repository Checks

## Status

Accepted on merge of the pull request that introduces it. The user requested this tooling on 2026-12-05. If that pull request is closed without merging, this record should be marked `abandoned`.

## Context

The vault is edited by the user and by several agent tools (Claude Code, Codex, OpenCode, Hermes and possibly others). `AGENTS.md` sets the rules: epistemic discipline, no silent rewriting of foundational positions, canonical status notes, and keeping `Private Notes/` out of the public repository. Until now these rules depended on each agent reading and remembering them. Nothing checked them mechanically, and the repository is public.

Each tool has its own conventions for instructions and reusable procedures. Keeping a separate copy for each tool would drift.

## Decision

1. **One instruction source.** `AGENTS.md` remains the single source of agent instructions. Tool-specific files only point to it. `CLAUDE.md` imports `AGENTS.md` for Claude Code. Codex, OpenCode and Hermes read `AGENTS.md` natively.
2. **One skill source in a cross-tool format.** Reusable procedures are Agent Skills (`SKILL.md` with `name` and `description` frontmatter) in `.agents/skills/`. Claude Code reads them through a `.claude/skills` symlink. Skills reference the vault's templates and `AGENTS.md` rather than restating them.
3. **Mechanical checks, tool-agnostic.** `scripts/vault_check.py` (Python standard library only) checks for tracked `Private Notes/` files, likely secrets, broken wiki-links and frontmatter problems. It runs in three places: by hand, in a shared Git pre-commit hook (`.githooks/`, enabled per clone), and in GitHub Actions on every pull request and push to `main`.
4. **Review gates.** Pull request and issue templates, plus `CODEOWNERS` for foundational paths, agent configuration and automation.

## Options considered

- **Instructions only (status quo).** No maintenance cost, but compliance depends on each agent's attention, and a privacy leak in a public repository is costly and hard to reverse.
- **Per-tool skill copies** (`.claude/skills`, `.opencode/skills`, `~/.hermes/skills`). Native for each tool, but every procedure would be duplicated and would drift.
- **Tool-specific hooks** (for example Claude Code `PreToolUse` hooks). They give stronger in-session enforcement, but only for one tool. A Git hook plus CI covers every tool and human. Tool-specific hooks can be added later as a supplement.
- **Third-party secret scanners in CI** (for example gitleaks). Broader secret coverage, but they add an external dependency. GitHub secret scanning and push protection complement the script's simple patterns. The user reported enabling the recommended repository security settings on 2026-12-05. Private vulnerability reporting was confirmed enabled through the GitHub API. Secret scanning status was not visible to the agent.

## Rationale

- Keeping one source for instructions and one for skills avoids competing versions. This follows the vault's canonical-source rule (`00 - Start Here/Vault Conventions.md#Canonical sources and drift prevention`).
- `.agents/skills/` is the location most widely shared across current tools. See Evidence.
- Mechanical checks are a form of external governance. They constrain what lands in the repository regardless of which agent is acting, in line with Core Principle 9.

## Evidence

Tool documentation consulted on 2026-12-05. These are vendor documents, not independent verification. Behaviour was not tested in every tool.

- OpenAI Codex documentation (developers.openai.com/codex/skills): Codex scans `.agents/skills` from the working directory up to the repository root, and follows symlinked skill folders.
- OpenCode documentation (opencode.ai/docs/skills): OpenCode reads project skills from `.opencode/skills`, `.claude/skills` and `.agents/skills`. When the same skill name appears in more than one source, the source registered later wins.
- Hermes Agent documentation (hermes-agent.nousresearch.com, Skills and Context Files pages): Hermes discovers project skills in `<project>/.agents/skills/` for trusted repositories (`hermes skills trust`). It loads one project context file, choosing the first that exists from `.hermes.md`, `AGENTS.override.md`, `AGENTS.md`, `CLAUDE.md`. It does not document reading `.claude/skills`.
- Claude Code reads project skills from `.claude/skills/` and project instructions from `CLAUDE.md`, which can import other files with `@path`.

## Consequences

- New procedures go in `.agents/skills/<name>/SKILL.md`. Edit skills only there.
- OpenCode may see each skill twice, through `.claude/skills` and `.agents/skills`. The content is identical, so this is harmless.
- Each clone must run `git config core.hooksPath .githooks` once to enable the hook. CI is the backstop for clones that have not.
- The script reports several existing note `type` values that `Vault Conventions` does not list (`concept`, `implementation`, `planning`, `history`) as warnings. Whether to add them to the conventions or retype those notes is left open.
- `.githooks/`, `scripts/` and `.github/workflows/` are repository tooling. They are not Elio application or runtime code. See [[05 - Implementation/Current Implementation]].

## Review conditions

Revisit this decision if any of the following happens:

- A tool the project relies on stops reading `.agents/skills` or `AGENTS.md`.
- The checks produce frequent false positives that agents learn to bypass.
- Implementation code arrives. Its checks (tests, dependency scanning) belong to its own repository or need a separate decision.
