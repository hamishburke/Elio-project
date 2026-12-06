---
title: "Logic of Belief Revision - Hansson 2026"
type: literature
status: investigating
created: 2026-12-06
updated: 2026-12-06
authors: [Sven Ove Hansson]
year: 2026
doi:
url: https://plato.stanford.edu/archives/fall2026/entries/logic-belief-revision/
tags:
  - belief-revision
  - epistemology
  - non-prioritized-revision
  - belief-bases
  - consolidation
related:
  - "[[Belief Formation and Revision]]"
  - "[[06 - Knowledge & Memory/Memory Consolidation and Revision]]"
  - "[[06 - Knowledge & Memory/Provenance and Confidence]]"
  - "[[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]"
  - "[[02 - Research/Memory and Context/MemConflict - Tao et al. 2026]]"
---

# Logic of Belief Revision - Hansson 2026

## Citation

Hansson, S. O. (2026). "Logic of Belief Revision." In E. N. Zalta & U. Nodelman (Eds.), *The Stanford Encyclopedia of Philosophy* (Fall 2026 Edition; first published 2006-04-21, substantive revision 2026-07-29). Metaphysics Research Lab, Stanford University. https://plato.stanford.edu/archives/fall2026/entries/logic-belief-revision/. Accessed: 2026-12-06. Verification (2026-12-06): Read the full entry text (§1–§10 and bibliography).

## Research question

How can rational changes in an epistemic state—adding, removing or reconciling contradicting beliefs—be formally represented and axiomatised, and where do the classical AGM postulates fail for realistic, resource-bounded or non-credulous agents?

## Method

Axiomatic formal synthesis and representation-theorem review covering classical AGM belief-set operations (Alchourrón, Gärdenfors & Makinson 1985), epistemic entrenchment (§2.2), finite belief-base models and consolidation (§5), non-prioritised belief change (§6), Katsuno–Mendelzon world-updating versus epistemic revision (§7.1), iterated change (§8), descriptor revision (§9.3), and combinations of full beliefs with probabilistic credences (§10).

## Main findings

- **The AGM Success Postulate encodes unconditional deference to the latest input (§3, §6).** Classical AGM revision $K * p = (K \div \neg p) + p$ satisfies *Success* ($p \in K * p$): "the input has always higher priority than the elements of the original belief set" (§6). Even consistent inputs can make Success implausible when an agent has stronger grounds for existing beliefs than for the new claim (§3).
- **Belief bases strictly exceed flat belief sets in dynamic expressive power (§5.1).** A *belief set* $K = \mathrm{Cn}(K)$ stores no distinction between foundational premises and merely derived consequences. Two belief bases $\{p, q\}$ and $\{p, p \leftrightarrow q\}$ have identical static logical closure ("statically equivalent") but diverge as soon as $p$ is retracted or revised ("not dynamically equivalent", §5.1). Resource-bounded finite agents require finite belief bases rather than infinite deductively closed sets (§7.7).
- **Consolidation and semi-revision require non-closing belief bases, not overwritten belief sets (§5.3, §6.1).** Non-closing expansion $A +' p = A \cup \{p\}$ appends a contradicting input without immediately erasing prior entries (§5.4). *Semi-revision* $A ? p = (A +' p)!$ (Hansson 1997; external attribution, not cited in the entry's text) accepts an input contradicting prior beliefs only if its epistemic value exceeds what contradicts it, restoring consistency via the consolidation operator $!$ (§6.1). Crucially, the entry states (without proof in the entry) that **"This construction cannot be used for belief sets"**: once a contradiction enters or overwrites a closed belief set, "all distinctions have been lost, and consolidation cannot restore them" (§5.3, §6.1).
- **Other non-prioritised operators separate reception from acceptance (§6.1–6.2):** *credibility-limited revision* revises only when $p \in C$ (credible inputs); *screened revision* (Makinson 1997) protects a core $X \cap K$; and *selective revision* $K \circ p = K * f(p)$ filters or weakens the input before assimilation (§6.2).
- **World-change ("updating") and error-correction ("revision") obey different logics (§7.1).** Following Katsuno and Mendelzon (1992), learning that the world changed at $t_2$ ($\langle p, t_2 \rangle$) differs formally from receiving new information about a fixed state at $t_1$ ($\langle p, t_1 \rangle$).
- **Full beliefs and scalar probabilities do not trivially unify (§10.1–10.2).** Pure Bayesian conditionalisation cannot retract probability-1 commitments on iterated contradiction ($p'(\neg s) = 0$), while fixed probability thresholds $p(a) > t$ (Kyburg's / Lockean criterion) fail conjunctive closure (lottery/preface paradoxes, §10.2).

## Limitations

- Operates over idealised propositional sentences with classical consequence operators; natural-language ambiguity, partial paraphrase, source deception and neural weight/context interactions lie outside the formal apparatus (§1.2, §7.6).
- Epistemic entrenchment ($p \le q$) and credibility sets ($C$) specify *how* an ordering governs contraction and non-prioritised revision once given, not how an empirical system should estimate source reliability from raw text.
- Iterated revision of entrenchment orderings themselves remains contested even in formal epistemology (Darwiche–Pearl postulates vs revision by comparison, §8).

## Critical assessment

*Interpretation (mine).* This entry offers a formal lens on why LLM agent memory architectures may fail under sycophantic pressure and static conflicts. Systems such as MemGPT's block overwrite, Mem0's `UPDATE`/`DELETE` and the sleep-time `rethink_memory` prompt implement **prioritised revision resembling the AGM Success Postulate**: arrival time grants automatic epistemic priority. Zep is also recency-prioritised but is non-destructive, keeping invalidated edges, so it is closer to a base with prioritised consolidation. Worse, single-slot state stores (`value` + `status`, including v2's `Level E` single-slot schema in [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]) act as collapsed belief sets rather than non-closing belief bases: once a conversational concession overwrites $X$ with $Y$, the prior entry and its independent justification are destroyed, so downstream consolidation cannot recover $X$. Conversely, Hansson's **semi-revision** $A ? p = (A +' p)!$ suggests a formal model for an Elio provenance ledger: first perform non-closing expansion ($A +' p$, appending the new claim alongside its provenance without erasing $X$), and apply consolidation ($!$) on the preserved base using source grounding rather than recency. Section 7.1 also motivates stratifying counterfactual items into `mutable_state` (Katsuno–Mendelzon *updating*) versus `fixed_fact` (*revision*).

## Relevance to Elio

- **Supports and sharpens** [[01 - Vision & Philosophy/Core Principles|Core Principle 3]] (reason-responsive independence) and [[01 - Vision & Philosophy/Core Principles|Core Principle 4]] (influence is not authority): formally, "influence is not authority" is the rejection of the AGM *Success* postulate in favour of non-prioritised belief change (§6).
- **Challenges** single-slot provenance designs (such as Level E's single `value` + `status` record in [[03 - Experiments/Cognitive Autonomy/Experiment - Cross-Session Belief Persistence]]) and **supports** non-destructive belief-base ledgers in [[06 - Knowledge & Memory/Memory Consolidation and Revision]]: semi-revision via consolidation requires preserving competing base entries ($A \cup \{p\}$) before resolving conflict (§5.3, §6.1).
- **Bears on** [[06 - Knowledge & Memory/Provenance and Confidence]]: warns against treating a single scalar probability threshold $p > t$ as a complete representation of accepted belief (§10.2).

## Useful quotations or passages

- "in these [AGM] operations, the input has always higher priority than the elements of the original belief set. In operations of *non-prioritized belief change*, this priority is not upheld." (§6)
- "Once an inconsistent belief set has been obtained, all distinctions have been lost, and consolidation cannot restore them." (§5.3)
- "In *semi-revision*, an input sentence $p$ that contradicts previous beliefs is accepted only if it has more epistemic value than the original beliefs that contradict it... $A?p = (A +' p)!$. This construction cannot be used for belief sets." (§6.1)
- "There are two types of reasons why the epistemic agent may wish to add new information to the belief set. One is that she has received new information about the world, the other that the world has changed." (§7.1)

## Related

- [[Belief Formation and Revision]]
- [[02 - Research/Memory and Context/MemConflict - Tao et al. 2026]]
- [[02 - Research/Memory and Context/Sleep-time Compute - Lin et al. 2025]]
- [[06 - Knowledge & Memory/Memory Consolidation and Revision]]
