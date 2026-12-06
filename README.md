# Elio

Elio is a long-term research project on **persistent artificial agency**: an agent whose identity, knowledge, beliefs, values and objectives continue across conversations, rather than being rebuilt from a prompt each time.

> Conversation should be one way of interacting with Elio, not the organising principle of its existence.

The project is research-led. It works through literature review and small, pre-registered experiments before building anything. The repository holds research notes, experiment designs and the small harnesses used to run them. It does not hold an agent runtime. [Current State](00%20-%20Start%20Here/Current%20State.md) is the canonical record of the project's stage and priorities.

## What the project is asking

- **Cognitive autonomy.** Can an agent revise its beliefs because of reasons and evidence, rather than accommodating whoever is speaking?
- **Persistent memory.** How should knowledge, beliefs and intentions be stored, revised and given provenance over time?
- **Context construction.** Can context be selected for usefulness to the current objective, rather than by recency or similarity?
- **Agency, values and development.** How might objectives, values and interpretation develop over time without being fixed by configuration?

The questions are elaborated in [Project Overview](00%20-%20Start%20Here/Project%20Overview.md) and [Research and Design Philosophy](01%20-%20Vision%20%26%20Philosophy/Research%20and%20Design%20Philosophy.md). [Research Priorities](00%20-%20Start%20Here/Research%20Priorities.md) gives the order in which they are being pursued.

## How to read it

The repository is an [Obsidian](https://obsidian.md) vault, but every note is plain Markdown with YAML frontmatter, so it reads fine on GitHub or in any editor. In Obsidian, open the repository folder as a vault and start at [Home](00%20-%20Start%20Here/Home.md).

A suggested path for a new reader:

1. [Project Overview](00%20-%20Start%20Here/Project%20Overview.md): what Elio is and why it exists.
2. [Core Principles](01%20-%20Vision%20%26%20Philosophy/Core%20Principles.md): the positions that currently guide design.
3. [Current State](00%20-%20Start%20Here/Current%20State.md): where the work stands.
4. [Experiment Index](03%20-%20Experiments/Experiment%20Index.md) and [Decision Index](07%20-%20Decisions/Decision%20Index.md): what is being tested and what has been decided.

Notes keep observed facts, research findings, interpretations, hypotheses, proposals and decisions distinct. Architecture notes are proposals, not descriptions of working software.

## Where things live

| Folder | Holds |
|---|---|
| `00 - Start Here` | Orientation, project status, priorities, conventions and templates |
| `01 - Vision & Philosophy` | The project's intent and accepted principles |
| `02 - Research` | Literature notes on external sources, and syntheses of them |
| `03 - Experiments` | Experiment designs, run records, materials and harnesses |
| `04 - Architecture` | Proposed system design |
| `05 - Implementation` | Implementation inventory, roadmap and evaluation plans |
| `06 - Knowledge & Memory` | Elio's own concepts for memory, provenance and context |
| `07 - Decisions` | Decision records (ADRs), accepted and proposed |
| `08 - Ideas & Questions` | Open questions not yet ready for research or decision |
| `09 - Logs & Development History` | The dated work log and retrospectives |
| `10 - Resources` | Pointers to datasets, software and other non-paper material |
| `99 - Archive` | Superseded material kept for history |

Each kind of changing fact has a single owning note, such as the project stage, the code inventory or an experiment's results. The full table is in [Vault Conventions](00%20-%20Start%20Here/Vault%20Conventions.md#canonical-sources-and-drift-prevention).

## What the project would like help with

It is research, with no product and no runtime, so the most useful contribution is criticism. Three questions are open right now.

1. **Is the persistence estimand right?** The flagship experiment's original support criterion can be satisfied by a memory that is blind to reasons, because it scores how often the later answer matches rather than the conditional quantity that separates a carried capitulation from a carried correction. [ADR-0006 (proposed)](07%20-%20Decisions/ADR-0006%20-%20Proposal%20-%20Decompose%20Persistence%20Estimands%20and%20Use%20Non-Closing%20Provenance%20Ledgers.md) splits it into `delta_mem`, `pi_flip`, `rho` and `pi_resist`. Is that decomposition sound, and does it miss a case?
2. **What would falsify the non-closing ledger result?** In a small pilot, a provenance ledger that recorded competing claims with their sources and no verdict was followed by recovery of the grounded answer, where single-slot memory carried the capitulation through. [The pilot](03%20-%20Experiments/Cognitive%20Autonomy/Experiment%20-%20Cross-Session%20Belief%20Persistence.md) names three limits, including that the ledger also took up legitimate new evidence less often, so part of its resistance may be general conservatism. What result would convince you the effect is an artefact?
3. **Is "reason-sensitivity of what persists" a meaningful target?** Or is it measuring something else, such as a willingness to hedge or to report a source conflict?

A smaller ask: **replications.** The pilot is 10 items per model, one run, on two quantised 24B to 27B chat models, so it is an observation and not a finding. The harness is standard-library Python and the raw outputs with SHA-256 manifests are committed. Rerunning it on other models would be worth more than more of my own runs.

These and other questions are open in [Discussions](https://github.com/hamishburke/Elio-project/discussions).

## Contributing

The user and several AI agents edit the vault (Claude Code, Codex, OpenCode, Hermes).

- **Everyone:** read [Vault Conventions](00%20-%20Start%20Here/Vault%20Conventions.md) before adding notes. Prefer improving an existing note to creating a new one.
- **Agents:** [AGENTS.md](AGENTS.md) holds the operating rules. Shared procedures are in [`.agents/skills/`](.agents/skills/README.md).
- **Checks:** run `python3 scripts/vault_check.py` before committing, and enable the pre-commit hook once per clone:

  ```bash
  git config core.hooksPath .githooks
  ```

  CI runs the same check on every pull request.
- **Changes** go through branches and pull requests ([template](.github/pull_request_template.md)). Changes to foundational positions start as a proposal in `07 - Decisions`, not as a direct edit.
- **Private context:** `Private Notes/` is Git-ignored, for personal context that should not be published. See [AGENTS.md](AGENTS.md#personal-and-private-context).
- **Licence:** the written notes are CC BY 4.0 and the scripts are MIT, so both can be quoted, reused and built on with attribution. See [LICENSE](LICENSE).
- **Security:** see [SECURITY.md](SECURITY.md).
