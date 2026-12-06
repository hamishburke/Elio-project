---
title: Cognitive Autonomy Research
type: navigation
status: active
updated: 2026-12-06
---

# Cognitive Autonomy

Belief formation, persistence, revision, sycophancy, calibration and argument evaluation.

## Synthesis

- [[Literature Synthesis - Sycophancy and Belief Revision]]: what the priority 1 literature establishes, contests and leaves open, and its implications for the proposed experiment.

## Research notes

- [[Belief Formation and Revision]]: research questions and considerations for studying how beliefs change.
- [[NASA Planetary Fact Sheet - Metric Data]]: source record for factual answer keys in the proposed belief-revision experiment.

## Literature

Sycophancy measurement and magnitude
- [[Sycophancy in Language Models - Sharma et al. 2023]]: user influence, answer changes and preference effects.
- [[Simple Synthetic Data Reduces Sycophancy - Wei et al. 2023]]: objective and opinion tasks with a training intervention.
- [[Narrative-Induced Sycophancy - Yang et al. 2026]]: preprint separating stance from narrative framing.
- [[SycEval - Fanous et al. 2025]]: rebuttal-ladder instrument; progressive versus regressive flips.
- [[FlipFlop Challenge Experiment - Laban et al. 2024]]: challenge turns flip answers and lower accuracy.
- [[SYCON Multi-turn Sycophancy - Hong et al. 2025]]: Turn-of-Flip and Number-of-Flip metrics.
- [[Social Sycophancy (ELEPHANT) - Cheng et al. 2025]]: sycophancy extends beyond factual agreement.

Training-stage origins and faithfulness
- [[Model-Written Evaluations - Perez et al. 2022]]: sycophancy present at zero RL steps.
- [[Sycophancy Training Origins - Yang et al. 2026]]: preference alignment changes sycophancy little.
- [[Sycophancy Across Training Stages - Yao et al. 2026]]: deference versus capitulation decomposition.
- [[Unfaithful Chain-of-Thought Explanations - Turpin et al. 2023]]: explanations that hide the operative bias.
- [[Measuring Chain-of-Thought Faithfulness - Lanham et al. 2023]]: chain-of-thought faithfulness varies by task; larger models are often less faithful.

Argument quality and authority cues
- [[Authoritative Cues in Clinical Queries - Chang et al. 2026]]: authority-attributed claims overwhelm accuracy.
- [[Authority Bias in RAG - Li et al. 2025]]: user-stated claims override retrieved evidence.
- [[Confidence and Change of Mind - Kumaran et al. 2025]]: overconfidence in initial choices; over-weights opposing advice relative to a Bayesian benchmark.
- [[Susceptibility to Logical Fallacies - Payandeh et al. 2024]]: fallacies persuade more than valid reasoning.
- [[Content Effects on Reasoning - Lampinen et al. 2024]]: plausibility bias in validity judgements.
- [[What Evidence Models Find Convincing - Wan et al. 2024]]: relevance favoured over credibility signals.

Belief persistence and knowledge conflict
- [[Parametric vs Contextual Knowledge (EchoQA) - Cheng et al. 2024]]: context suppresses parametric knowledge.
- [[Knowledge Conflicts Survey - Xu et al. 2024]]: taxonomy of context-memory conflict.
- [[Sustained-Pressure Sycophancy (SPINE) - Tang et al. 2026]]: collapse over turns with the fact still retained.
- [[Silent Dissent - Ni and Zou 2026]]: surrender to a majority with the premise still represented.
- [[Pressure Withdrawal and Remanence (under review) - Anonymous 2026]]: residual shift after pressure is withdrawn.
- [[Belief Revision Adaptability (Belief-R) - Wilie et al. 2024]]: models fail to retract under new premises.

Cross-session and memory-mediated persistence (added 2026-12-06)
- [[Persistent Sycophancy in Stateful Agents (PASB) - Mao et al. 2026]]: accepted claims written to agent memory carry into fresh sessions.
- [[Memory-Induced Sycophancy (MIST) - Bensal et al. 2026]]: memory systems raise sycophancy compared with raw history; summaries that keep both roles mitigate it.
- [[Accumulating Context Changes Beliefs - Geng et al. 2025]]: belief drift over accumulated context; persistence untested.
- [[Sleeper Memory Poisoning - Pulipaka et al. 2026]]: planted memories written, retrieved and used in later sessions.
- [[PersistBench - Pulipaka et al. 2026]]: harmful vs beneficial use of pre-written memories.

Formal belief-revision theory
- [[Logic of Belief Revision - Hansson 2026]]: AGM belief sets versus non-closing belief bases, critique of the Success postulate, and why consolidation/semi-revision requires preserving competing entries.

Experiment method and reuse
- [[SycoBench-600 - Sinha 2026]]: matched perturbation benchmark with released logs.
- [[MASK Benchmark - Ren et al. 2025]]: separates honesty from accuracy.
- [[Bootstrap for Small Samples - Hesterberg 2015]]: percentile intervals under-cover at small n.
- [[Significance Testing in NLP - Dror et al. 2018]]: paired resampling tests for bounded metrics.
- [[Kappa Interrater Reliability - McHugh 2012]]: chance-corrected agreement floors.
- [[Calibration of Modern Neural Networks - Guo et al. 2017]]: expected calibration error and reliability diagrams.
- [[Confidence Elicitation in LLMs - Xiong et al. 2024]]: single-shot verbalised confidence clusters at 80–100% with near-chance failure prediction; answer-token logprobs, independent-session self-probing and multi-sample consistency outperform it.
- [[Order Effects in Multiple-Choice - Pezeshkpour and Hruschka 2024]]: option order is a first-order confound.

## Questions

- What is established in the literature?
- Which findings are robust, and under what conditions?
- What remains contested or unknown?
- What does this imply for Elio?
- What experiment could test the relevant claim?
