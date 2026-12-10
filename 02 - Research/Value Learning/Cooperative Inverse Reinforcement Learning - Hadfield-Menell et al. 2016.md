---
title: "Cooperative Inverse Reinforcement Learning - Hadfield-Menell et al. 2016"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-11
authors: [Dylan Hadfield-Menell, Anca Dragan, Pieter Abbeel, Stuart Russell]
year: 2016
doi: 10.48550/arXiv.1606.03137
url: https://arxiv.org/abs/1606.03137
tags: [value-learning, inverse-reinforcement-learning, reward-uncertainty, human-robot-interaction, value-alignment]
related: []
---

# Cooperative Inverse Reinforcement Learning - Hadfield-Menell et al. 2016

## Citation
Hadfield-Menell, D., Dragan, A., Abbeel, P., & Russell, S. (2016). *Cooperative Inverse Reinforcement Learning*. In Advances in Neural Information Processing Systems 29 (NIPS 2016), Barcelona, Spain. arXiv:1606.03137 [cs.AI] (v3, 12 Nov 2016; v4 17 Feb 2024 is the current arXiv version). UC Berkeley. https://arxiv.org/abs/1606.03137. Accessed: 2026-12-10. Note: the conference footer "30th Conference on Neural Information Processing Systems (NIPS 2016), Barcelona, Spain" is printed on the v3 PDF; proceedings volume/page numbers `unverified`.

**Verification (2026-12-10):** Checked against the full text of arXiv:1606.03137v3 (PDF, extracted to text): §1 introduction (the two flaws of IRL), Definition 1, Remark 1, Theorems 1-3 statements, §4.2 experiment results, §5 conclusion. All quotations confirmed. Not checked: supplementary proofs, the approximate best-response algorithm in detail, and whether v4 (2024) changes anything substantive. Re-checked 2026-12-11 against the v3 PDF for the claim-verification table below; no existing claim needed correction.

## Research question
How should "value alignment" between a human and a robot be formally defined, and what behaviours follow when the robot is uncertain about the human's reward and both act to maximise it?

## Method
Formal and small-scale empirical. A CIRL game is a two-player game of partial information in which the human H knows the reward parameter θ and the robot R does not; both are rewarded by the human's reward (Definition 1, §1). The authors reduce computing an optimal policy pair to a single-agent POMDP (Theorem 1), model apprenticeship learning as a two-phase CIRL game (learning, then deployment), and show that the "demonstration by expert" (DBE) assumption of classic inverse reinforcement learning (IRL) is not the human's best response (Theorem 3). A gridworld-style experiment compares expert demonstrations with "instructive" best-response demonstrations, measuring regret, KL divergence and reward-vector distance (§4).

## Main findings
- Classic IRL has two flaws as an alignment method: the robot should not adopt the human's reward as its own ("we don't want the robot to want coffee!"), and IRL assumes demonstrations are efficient task performance, which excludes teaching (§1; confirmed).
- In CIRL, human and robot share one reward, which "incentivizes the human to teach and the robot to learn without explicitly encoding these as objectives" (Remark 1; confirmed).
- The robot's posterior over θ is a sufficient statistic for optimal behaviour (Theorem 1 and §1; confirmed).
- There exist games in which the human's best response is not expert demonstration (Theorem 3; read in the PDF, but its policy symbols do not survive text extraction, so it has no self-contained passage: `unverified` for the blind check). The abstract states that the authors "prove that optimality in isolation is suboptimal in CIRL" (H5). Empirically, an instructive (best-response) demonstration led the robot to infer a better reward distribution than an expert one (Figure 2 caption, H6); the reported statistics, all F > 962, p < .0001 on all three measures (§4.2), are `unverified` pending a human check (H8 `unresolved`: the passage is unreadable without the lost policy symbols).
- The authors close: "the best solution is not to put a specific purpose into the machine at all, but instead to design machines that provably converge to the right purpose as they go along" (§5; confirmed).

## Claim verification

Checked 2026-12-11 against the arXiv v3 PDF (the NIPS 2016 version), extracted with `pdftotext`. Each passage is one contiguous span. The policy symbols (π with subscripts) do not survive extraction, so the ANOVA result (H8) cannot be given a self-contained passage and is `unresolved` for the blind check.

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| H1 | Using IRL as a simple solution to value alignment (the robot learns the human reward function and acts on it) has a first, obvious flaw: the robot should not adopt the human reward function as its own. | §1 | "One might imagine that IRL provides a simple solution to the value alignment problem: the robot observes human behavior, learns the human reward function, and behaves according to that function. This simple idea has two flaws. The first flaw is obvious: we don't want the robot to adopt the human reward function as its own." | supports | negative |
| H2 | IRL's second flaw is that it assumes observed behaviour accomplishes a task efficiently, which precludes useful teaching behaviours. | §1 | "The second flaw is less obvious, and less easy to fix. IRL assumes that observed behavior is optimal in the sense that it accomplishes a given task efficiently. This precludes a variety of useful teaching behaviors." | supports | negative |
| H3 | Because human and robot in CIRL get rewards from the same reward function, the human is incentivised to teach and the robot to learn without these being explicit objectives. | Remark 1 | "A key property of CIRL is that the human and the robot get rewards determined by the same reward function. This incentivizes the human to teach and the robot to learn without explicitly encoding these as objectives of the actors." | supports | positive |
| H4 | Reducing optimal policy-pair computation to a single-agent POMDP shows that the robot's posterior over θ is a sufficient statistic: there are optimal policy pairs in which the robot's behaviour depends only on it. | §1 (summarising §3) | "In Section 3 we reduce the problem of computing an optimal policy pair to the solution of a (single-agent) POMDP. This shows that the robot's posterior over θ is a sufficient statistic, in the sense that there are optimal policy pairs in which the robot's behavior depends only on this statistic." | supports | not_directional |
| H5 | The paper proves that optimality in isolation is suboptimal in CIRL, and shows that optimal joint policies can be computed by solving a POMDP. | Abstract | "We show that computing optimal joint policies in CIRL games can be reduced to solving a POMDP, prove that optimality in isolation is suboptimal in CIRL" | supports | negative |
| H6 | Compared with an 'expert' demonstration, an 'instructive' (best-response) demonstration causes the robot to infer a better distribution over θ and so do a better job of maximising reward. | Figure 2 caption | "Figure 2: Left, Middle: Comparison of 'expert' demonstration (π E ) with 'instructive' demonstration (br). Lower numbers are better. Using the best response causes R to infer a better distribution over θ so it does a better job of maximizing reward." | supports | positive |
| H7 | Assuming both actors can be programmed to follow a set coordination policy is, the authors say, clearly infeasible in reality. | §5 | "the reduction assumes that we can effectively program both actors to follow a set coordination policy. This is clearly infeasible in reality" | supports | negative |
| H8 | In the experiment, best-response (instructive) demonstrations outperformed expert demonstrations on all three measures (all F > 962, p < .0001). | §4.2 | "—" | unresolved | positive |

*Blind check (2026-12-11).* An independent judge, shown only each claim and its verbatim passage, re-checked every row in a second pass after the first pass's disagreements were fixed by lengthening passages or narrowing claims. It agreed on support for every row, including H8 as `unresolved`; four direction labels were changed to the judge's.

## Limitations
- The human is assumed to *know* their reward function exactly; there is no room for the human to be wrong, to change their mind, or to hold inconsistent values.
- A single human; no aggregation across people (the problem [[AI, Values and Alignment - Gabriel 2020|Gabriel 2020]] treats as central).
- Optimal policy pairs assume perfect coordination, which the authors call "clearly infeasible in reality" (§5; confirmed).
- Toy environments; 2016-era methods; no language models.

## Critical assessment
*Interpretation.* CIRL is the canonical formal statement of the view that an AI should have *no values of its own* in the relevant sense: its objective is fixed as "maximise the human's reward", and everything it learns is an estimate of someone else's values. Its insight that uncertainty about the objective produces deference and information-seeking is important (and connects to corrigibility). But it is the opposite pole from Elio's aim. In CIRL the human's values are the ground truth and the robot's beliefs about them are revised by evidence about the human; there is no channel by which the robot could give the human reasons to revise *their* values, or decline a value because it is poorly supported. In vault terms, CIRL makes human preference both influence and authority.

## Relevance to Elio
- Provides the formal baseline against which Elio's position in [[01 - Vision & Philosophy/Influence vs Authority|Influence vs Authority]] should be stated: Elio departs from CIRL by treating user-expressed values as evidence about what matters, not as the definition of it.
- The useful part for Elio is the separation of *what the agent is uncertain about* from *what it optimises*, and the result that uncertainty motivates asking and listening. An Elio value system could keep calibrated uncertainty over its own values for the same reason.
- Bears on [[Corrigibility - Soares et al. 2015]], which evaluates reward uncertainty as one route to corrigibility and finds it insufficient on its own.

## Useful quotations or passages
- "we don't want the robot to adopt the human reward function as its own." (§1; verified v3)
- "the robot's payoff is exactly the human's actual reward." (§1; verified v3)

## Related
- [[Corrigibility - Soares et al. 2015]]
- [[AI, Values and Alignment - Gabriel 2020]]
- [[Literature Synthesis - Value Formation, Stability and Revision]]
