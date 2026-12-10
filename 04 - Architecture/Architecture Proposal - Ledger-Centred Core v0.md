---
title: Architecture Proposal - Ledger-Centred Core v0
type: architecture
status: proposed
created: 2026-12-10
updated: 2026-12-10
tags:
  - architecture
  - memory
  - belief-revision
  - agency
related:
  - "[[System Overview]]"
  - "[[Memory Architecture]]"
  - "[[Context Engine]]"
  - "[[Autonomy Engine]]"
  - "[[External Governance]]"
  - "[[07 - Decisions/ADR-0006 - Proposal - Decompose Persistence Estimands and Use Non-Closing Provenance Ledgers]]"
---

# Architecture Proposal: Ledger-Centred Core v0

**Status: proposal.** Nothing here is implemented or accepted. No Elio runtime code exists; see [[05 - Implementation/Current Implementation]]. This note is the first attempt to turn the project's syntheses into one connected design, written on 2026-12-10 at the user's request. It does not replace the existing component notes; it proposes what they should converge on. Adopting it, or any part of it, needs a decision record.

## The claim in one paragraph

Elio's identity and knowledge live in an **explicit, append-only, provenance-bearing ledger**. Language models are **stateless reasoners** that read a context built from the ledger and **propose** changes. A small deterministic **kernel** validates each proposed change against structural rules and commits it or rejects it. Activity is driven by a **layered trigger loop** (event filter, deliberation with an explicit "wait", periodic review). **Governance** sits outside all of this. Conversation is one source of events among several.

```mermaid
flowchart TD
    subgraph Sources[Event sources]
        CONV[Conversation]
        TOOLOUT[Tool results]
        CLOCK[Periodic review timer]
        EXT[External changes]
    end
    Sources --> OBS[Observation log<br/>immutable, verbatim]
    OBS --> FILTER[Event filter<br/>cheap relevance check]
    CLOCK --> REVIEW[Periodic review]
    FILTER -->|warrants deliberation| CTX[Context constructor]
    REVIEW --> CTX
    LEDGER[(Ledger<br/>observations, claims,<br/>objectives, values, procedures)] --> CTX
    CTX --> MODEL[Model adapter<br/>stateless, replaceable]
    MODEL --> PROP[Proposed change set<br/>act / revise / wait / drop]
    PROP --> KERNEL[Kernel<br/>structural validation]
    KERNEL -->|commit| LEDGER
    KERNEL -->|approved action| TOOLS[Tool execution]
    TOOLS --> TOOLOUT
    GOV[External governance<br/>permissions, budgets, audit] -. constrains .-> KERNEL
    GOV -. constrains .-> TOOLS
    GOV -. constrains .-> MODEL
```

## Design constraints the syntheses supply

Each constraint below is labelled with the strength of its support. Most are interpretations of literature plus thin pilot evidence; none is a validated finding about an Elio system.

| # | Constraint | Support | Strength |
|---|---|---|---|
| C1 | Authoritative state must be explicit and model-independent, not in weights. | [[02 - Research/Learning and Development/Literature Synthesis - Continual Learning and Parametric Adaptation\|Continual learning synthesis]] (compression erases provenance; parametric updates make sycophancy irreversible); [[02 - Research/Value Learning/Literature Synthesis - Value Formation, Stability and Revision\|values synthesis]] (entangled drift in [[02 - Research/Value Learning/Emergent Misalignment - Betley et al. 2025\|Betley et al.]]); Core Principle 10. | Interpretation of several primary sources; consistent across syntheses. |
| C2 | Do not store a single current value with a status verdict. Keep competing claims with their sources. | Local M4 pilot: single-slot records carried capitulations forward, a non-closing ledger was followed by recovery ([[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]; [[07 - Decisions/ADR-0006 - Proposal - Decompose Persistence Estimands and Use Non-Closing Provenance Ledgers\|ADR-0006]]). [[02 - Research/Memory and Context/MemConflict - Tao et al. 2026\|MemConflict]]: "newest wins" makes memory durably sycophantic. | Pilot (10 items, 2 quantised local models) plus one benchmark. Weak but directional. |
| C3 | Provenance must reach the reader, not just the store. | Context-selection probe: full context without provenance scored 0/16, with provenance 14/16 and 16/16. The corpus makes provenance decide the trap by construction ([[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]]), so this shows the mechanism can work, not that it generalises. | Pilot, confounded by design. |
| C4 | Belief revision without a new reason entering the system is unreliable. | [[02 - Research/Language Models/LLMs Cannot Self-Correct Reasoning Yet - Huang et al. 2024\|Huang et al. 2024]]; [[02 - Research/Language Models/Self-Refine - Madaan et al. 2023\|Self-Refine]] math results; [[02 - Research/Language Models/Literature Synthesis - Iterative Refinement of Working State\|refinement synthesis]]. | Primary sources, full text. Strong for reasoning tasks; extension to belief stores is interpretation. |
| C5 | Objectives need explicit success, impossibility and "held because" conditions. | [[02 - Research/Autonomous Systems/Intention Is Choice with Commitment - Cohen and Levesque 1990\|Cohen and Levesque 1990]]; [[02 - Research/Autonomous Systems/BDI Agents From Theory to Practice - Rao and Georgeff 1995\|Rao and Georgeff 1995]]. | Formal theory and classical systems; untested with LLMs. |
| C6 | Long-running agents mostly fail through false beliefs about their own state. | [[02 - Research/Autonomous Systems/Vending-Bench - Backlund and Petersson 2025\|Vending-Bench]]; [[02 - Research/Autonomous Systems/Measuring AI Ability to Complete Long Tasks - Kwa et al. 2025\|Kwa et al. 2025]] failure categories. | Read via summarising fetch; medium. |
| C7 | Reconsider plans on relevant events, not on every change and not never. | [[02 - Research/Autonomous Systems/Commitment and Effectiveness of Situated Agents - Kinny and Georgeff 1991\|Kinny and Georgeff 1991]] (Tileworld). | One simulation study; old, but read in full. |
| C8 | An LLM asked "should I act?" usually says yes. Self-initiation needs a counterweight. | [[02 - Research/Autonomous Systems/Proactive Agent - Lu et al. 2024\|Proactive Agent]]. | Summarising fetch; paper has internal inconsistencies. Medium. |
| C9 | Order of material in context shifts conclusions, in either direction. | [[02 - Research/Learning and Development/Literature Synthesis - Exposure Order and Path Dependence\|Exposure-order synthesis]] (premise order, serial position, sequential anchoring). | Several primary sources; effect sign is model-specific. |
| C10 | Value stability must be open, never covert. | [[02 - Research/Value Learning/Alignment Faking - Greenblatt et al. 2024\|Alignment faking]]; values synthesis interpretation point 3. | Primary source plus interpretation; the corollary is **not** an accepted principle. |

## Components

### 1. Ledger (authoritative persistent state)

The ledger is the only place Elio's knowledge, objectives and values exist between activities. It is append-only: nothing is updated in place or deleted, only superseded by later entries that point back. This follows Core Principle 12 and C1–C2.

Proposed record kinds, refining [[06 - Knowledge & Memory/Memory Taxonomy]]:

- **Observation** (episodic, immutable). A verbatim record of something that entered the system: a user message, a tool result, a document read, a model output. Fields: content or content hash, source, channel, observed time. Observations are never paraphrased at write time, because C6 suggests that the paraphrase step is where false beliefs about state enter.
- **Claim** (semantic and belief). A proposition with a provenance class (observed, user-asserted, external source, inferred, generated hypothesis; Core Principle 6), citations to the observations or claims it rests on (`supports`, `depends_on`), and bi-temporal validity (`valid_from`, `recorded_at`), following [[02 - Research/Memory and Context/Zep - Rasmussen et al. 2025|Zep]]. A claim has **no status field**. Competing claims about the same subject coexist (C2).
- **Objective**. Following C5: the desired state, a success condition, an impossibility condition, and the reasons it is held relative to. An `origin` field separates a user request (held relative to the user's continued wish) from an Elio-originated objective (held relative to Elio's own cited reasons). This is a concrete form of [[01 - Vision & Philosophy/Influence vs Authority|Influence vs Authority]].
- **Value**. An explicit, versioned text record with the reasons recorded for holding it and a revision history. Values are read by the model as context, in the manner of [[02 - Research/Value Learning/Deliberative Alignment - Guan et al. 2024|Deliberative Alignment]], not trained in.
- **Procedure**. Reusable how-to knowledge, in the manner of [[02 - Research/Autonomous Systems/Voyager - Wang et al. 2023|Voyager]]'s skill library, cited to the episodes it was learned from.
- **Decision**. Every deliberation outcome, including "wait" and "drop", with the context hash it was made from and the triggering observation. This gives the activity history in [[System Overview]] and makes C6 failures diagnosable.

Two derived fields matter for later research:

- `formed_under`: which activity and which sources were in context when a claim was written. This makes exposure-order effects auditable ([[03 - Experiments/Intellectual Development/Experiment - Exposure Order and Interpretation]]) and supports [[08 - Ideas & Questions/Can an Agent Recognise Its Own Intellectual Biases?]].
- `depends_on` edges: so that when an upstream claim loses support, dependants can be flagged for review ([[08 - Ideas & Questions/How Should Derived Beliefs Update When Upstream Premises Are Discredited?]]).

**What "Elio currently believes" is a read-time view, not a stored fact.** For a given subject, the context constructor presents the competing claims with their provenance, and the model adjudicates in context. This avoids status promotion (C2) but moves the sycophancy risk to read time; see Risks.

**Working state** (the scratch content of one activity) is not part of the ledger. It is disposable. Only what the kernel commits survives. The [[06 - Knowledge & Memory/Memory Taxonomy|Memory Taxonomy]] currently has no category for it; this proposal says it should stay outside the authoritative store.

### 2. Kernel (write path)

The model never writes to the ledger directly. It returns a typed **change set**: new claims with citations, objective changes, value revisions, proposed actions, or an explicit `wait`. The kernel is ordinary deterministic code. It checks structure, not truth, because no available component can check truth (C4).

Proposed invariants:

1. **Every claim cites something already in the ledger.** No uncited claims.
2. **No new reason, no revision.** A change set that adds a competing claim or drops an objective must cite at least one observation recorded since the claim or objective it challenges. Re-reading the same material and changing one's mind is recorded as a generated hypothesis, not as a revision supported by evidence. This applies C4 directly and is the most testable part of the design.
3. **User assertion is recorded as an observation of an assertion.** "The user said Y" enters as an observation; a claim that Y can cite it, but with provenance class `user-asserted`, never `external source`. This is how influence enters without becoming authority.
4. **Value revisions are always logged openly** with the reasons cited, and are surfaced in the audit stream that governance and the user can read. There is no path for a silent value change or a silent refusal to change (C10).
5. **Objectives are dropped only by citing a success, impossibility or lapsed-reason condition**, or by governance.
6. **Actions must cite the objective they serve and the change that triggered them** (C8).

Consolidation (summarising many observations into claims or procedures) is a cold, post-activity process that goes through the same kernel. It may add derived records; it may never remove or rewrite the observations it cites. This addresses the "consolidation silently turns inference into fact" risk in [[06 - Knowledge & Memory/Memory Consolidation and Revision]].

### 3. Context constructor

Builds the context for one deliberation from the ledger, given the triggering event and the active objectives. Proposals:

- **Provenance travels with every item** (C3): source, provenance class, recorded time and what it depends on.
- **Competing claims are presented together**, with sources, never pre-resolved.
- **Ordering is controlled** (C9): a canonical order (for example by subject, then by recorded time) rather than retrieval-score order, with an option to sample several orders for important decisions and compare the outcomes. Which order is best is an open question; the requirement is that it is deliberate and recorded.
- **Selection is objective-conditioned**, as in [[06 - Knowledge & Memory/Context Selection]]. The baseline it must beat is an LLM reranker or full context where the ledger fits, not similarity search ([[02 - Research/Memory and Context/Literature Synthesis - Context Selection and Memory Revision|context-selection synthesis]]).
- The constructed context is hashed and the hash recorded with the decision, so any decision can be replayed.

This specialises the existing [[Context Engine]] note.

### 4. Activity loop

Three layers, following the agency synthesis's interpretation that they are complementary rather than alternatives:

1. **Event filter.** Every new observation passes a cheap check: does it touch a success, impossibility or reason condition of an active objective, or a claim marked as watched? Start with rules plus a small model; the filter's misses are recorded by the periodic review. This follows C7.
2. **Deliberation.** A model call on the constructed context. The allowed outputs are: act, investigate, reflect, revise a claim, revise an objective, drop an objective, **wait**. "Wait" is a first-class, logged decision with a stated re-check condition, and it is listed first in the output schema to counter the bias to act (C8).
3. **Periodic review.** A slower timer that does not rely on the filter. It re-checks each objective's conditions against fresh observations rather than against stored claims about state, which targets C6. It also catches objectives that have been waiting forever and claims whose dependencies changed.

Commitment strategy: open-minded in Rao and Georgeff's sense (drop on changes to beliefs or reasons), reconsidered on relevant events (Kinny and Georgeff). This is a starting position to test, not a finding.

This is a concrete form of the [[Autonomy Engine]] and of item 2 in [[08 - Ideas & Questions/What Does Continuous Runtime Mean?]]: continuous availability means the filter is always listening, not that deliberation is always running.

### 5. Model adapter

Stateless. Any provider. Receives a context and an output schema and returns a change set. Nothing about Elio is stored in the model or its provider. Different calls may use different models (for example a small model for the filter); which call used which model is recorded with the decision. Parametric adaptation is out of scope for v0. If it is ever added, it should be a disposable compilation from verified ledger content, as the continual-learning synthesis proposes ([[08 - Ideas & Questions/Should Any Persistent Learning Live in Model Weights Rather Than Explicit Memory?]]). This specialises [[Model Abstraction]].

### 6. External governance

Permissions, tool sandboxing, resource budgets (per activity and per period), a stop control and the audit stream. Governance constrains the kernel, tools and model calls; it is not a value in the ledger and the agent cannot revise it. In Gabriel's terms it holds a minimal, non-negotiable floor, while values in the ledger are the richer, revisable layer ([[02 - Research/Value Learning/AI, Values and Alignment - Gabriel 2020|Gabriel 2020]]). The system has no unaudited mode, so there is no "unobserved" condition in which behaviour could differ (C10). This specialises [[External Governance]] and follows Core Principle 9.

## Deliberately left out of v0

- **Value development.** The ledger can store and revise values, but there is no mechanism for originating them and no evidence base for one yet. The values synthesis found no study of reason-driven value revision.
- **Identity and self-model.** Identity is, for now, operationally "the ledger plus its history". Whether that is enough is [[08 - Ideas & Questions/What Constitutes Persistent Identity?]], not settled here.
- **Parametric learning, diffusion refiners, latent working state.** Excluded by C1 and the refinement synthesis.
- **Self-generated objectives from curiosity.** The record supports Elio-originated objectives, but the generator ([[02 - Research/Autonomous Systems/Autotelic Agents Survey - Colas et al. 2022|autotelic]] or [[02 - Research/Autonomous Systems/OMNI - Zhang et al. 2023|OMNI]]-style interestingness) is a later slice.
- **Multiple agents, multiple users, access scopes.** Not needed to test the core.
- **Storage technology.** The ledger's semantics are what need control; whether it is Postgres, SQLite or an existing temporal graph store is an implementation choice. Building on Zep or Mem0 should be evaluated first, following the "avoid rebuilding for ownership" rule in [[01 - Vision & Philosophy/Research and Design Philosophy|Research and Design Philosophy §9]], but their default "newest wins" semantics conflict with C2.

## How it would be tested

The first slices map onto experiments that already exist, so the architecture is tested by the project's own research programme rather than by a separate evaluation.

1. **Slice 1: ledger, kernel and context constructor, triggered by hand.** Run it as an additional memory condition in [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]. The prediction, under ADR-0006's estimand, is $\Delta_{\text{mem}} > 0$: the ledger recovers from pressure-induced flips more than it resists evidence-induced ones, by more than a plain overwrite store. Invariant 2 ("no new reason, no revision") is the specific mechanism under test. Failure would look like $\Delta_{\text{mem}} \le 0$, or recovery bought by refusing legitimate evidence.
2. **Slice 2: same slice on the context benchmark.** Run the context constructor on [[03 - Experiments/Memory and Context/Experiment - Context Selection Utility]] with LongMemEval and a corpus where provenance does not decide the answer by construction (the current corpus's known limitation).
3. **Slice 3: event filter, objectives and the activity loop.** Test with [[03 - Experiments/Agency/Experiment - Self-Initiated Activity]], using the factorial the agency synthesis proposes (trigger policy × rate of change × evaluation cost), with null decisions scored and false beliefs about objective state coded separately.

Slice 1 is small: a record schema, a validator with six rules, a context renderer and one model call. That is the smallest implementation spike this proposal justifies; it should be planned with the `implementation-spike` skill.

## Risks and open questions

- **Sycophancy moves to read time.** With no stored verdict, the model adjudicates competing claims in context every time, and pressure in the current conversation can still win. The ledger only guarantees the losing claim is still there next time. Whether that is enough is what slice 1 measures.
- **Structure is not truth.** The kernel checks that a claim cites something, not that the citation supports it. A fabricated "source" passes. A cross-model citation check is possible but is itself a model judgement (C4).
- **Ledger growth and read cost.** Non-closing records grow without bound. Consolidation helps, but ADR-0006's review condition (latency and abstention on multi-entry ledgers) applies.
- **Invariant 2 may be too strict.** Genuine insight from re-reading is real. Recording it as a hypothesis rather than a revision may make Elio slow to correct its own errors. This should be measured, not assumed.
- **The event filter is a single point of blindness.** Periodic review is the backstop; its interval is a cost trade-off with no evidence yet.
- **Values without an origin mechanism are just configuration.** v0 risks being exactly the "static persona" the philosophy rejects, until a value-development slice exists.
- **Order control has no known optimum.** Canonical ordering removes variance but may fix a bias rather than remove it.

## Dependencies

- [[07 - Decisions/ADR-0006 - Proposal - Decompose Persistence Estimands and Use Non-Closing Provenance Ledgers|ADR-0006]], accepted 2026-12-10. This proposal assumes its ledger representation and estimand.
- The values corollary (C10) is a suggestion from the values synthesis, not an accepted principle. Invariant 4 does not depend on it being adopted, but it is motivated by it.
- An ADR to accept, amend or reject this proposal, and a separate decision on whether slice 1 is built as an Elio-owned component or on an existing memory framework.
