# Research note: Diffusion-Based Refinement of LLM Reasoning

**Research area:** Diffusion language models, reasoning, agent architectures and context management  
**Date:** December 2026  
**Status:** Exploratory research hypothesis

## 1. Research motivation

The proposed architecture combines two different generative processes:

- **Autoregressive language model:** Generates information sequentially, investigates problems, uses tools and makes decisions.
- **Diffusion model:** Iteratively refines the intermediate representation that the autoregressive model uses for subsequent reasoning.

The central hypothesis is:

> Could a diffusion model improve an LLM's subsequent reasoning by continuously revising, reorganising and refining the intermediate representations on which that reasoning depends?

This is not simply an attempt to add another critic model. It explores whether iterative denoising and revision can provide a fundamentally different mechanism for maintaining an agent's evolving working state.

There is relevant research supporting several parts of this idea. In particular, diffusion-based chain-of-thought reasoning already exists, as do established methods for iterative LLM refinement and agent memory management.

The research gap is in bringing these mechanisms together.

---

## 2. Diffusion language models and iterative token revision

This literature establishes the underlying generative mechanism.

### 2.1 Foundational research

**[1] Structured Denoising Diffusion Models in Discrete State-Spaces (D3PM, 2021)**

Jacob Austin et al.  
NeurIPS 2021.

[Paper](https://arxiv.org/abs/2107.03006)

Introduces a general framework for diffusion over discrete state spaces.

Particularly relevant because it explores different transition matrices for corrupting discrete data, including:

- Uniform transitions.
- Embedding-distance-based transitions.
- Absorbing states, such as masking.

This provides the mathematical foundation for the distinction between masked diffusion and random-token corruption.

**Relevance:** Establishes that diffusion need not operate through masking. It can operate directly over categorical token states.

**[2] Diffusion-LM Improves Controllable Text Generation (2022)**

Xiang Li et al.  
NeurIPS 2022.

[Paper](https://arxiv.org/abs/2205.14217)

Uses continuous diffusion to iteratively denoise Gaussian vectors into word embeddings.

An interesting feature is that generation passes through intermediate latent representations rather than immediately committing to discrete words.

The paper demonstrates controllable text generation through gradient-based manipulation of these intermediate representations.

**Relevance:** Supports investigating whether a diffusion model could refine a continuous representation of reasoning rather than directly editing natural-language tokens.

**[3] Discrete Diffusion Modeling by Estimating the Ratios of the Data Distribution (SEDD, 2024)**

Aaron Lou, Chenlin Meng and Stefano Ermon.  
ICML 2024.

[Paper](https://arxiv.org/abs/2310.16834)

Introduces Score Entropy Discrete Diffusion (SEDD).

The paper develops a score-matching approach for discrete diffusion and demonstrates competitive language-modelling performance.

Importantly, it works with discrete-state corruption processes rather than requiring continuous Gaussian noise.

**Relevance:** A useful foundation if experimenting with a diffusion model that directly modifies token sequences in an evolving reasoning state.

### 2.2 Surveys

**[4] A Survey of Discrete Diffusion for Text and Genomic Sequence Generation**

Lars de Groot, Ruurd Kuiper and Ayoub Bagheri.

[Paper](https://openreview.net/forum?id=ubOzVt7oMw)

A useful survey covering discrete diffusion formulations, transition processes, sampling strategies and applications to text and genomic sequences.

It compares different approaches, including uniform and absorbing-state corruption.

**Relevance:** A good starting point for understanding the design space of discrete diffusion before choosing a particular architecture.

**[5] An Overview of Discrete Diffusion Models in Natural Language Processing (2026)**

Yixuan Li et al.

[Paper](https://link.springer.com/article/10.1007/s44336-026-00040-5)

A newer review of discrete diffusion language modelling.

Covers the progression from D3PM and DiffusionBERT through larger models such as SEDD, MDLM, LLaDA and Dream.

Also discusses training, sampling, scalability and applications.

**Relevance:** Useful for understanding which discrete diffusion architectures are mature enough to experiment with and where current limitations remain.

---

## 3. Diffusion-based reasoning and self-correction

This is the most directly relevant body of research.

There are already papers investigating whether diffusion's iterative generation process can be used as a reasoning mechanism.

### 3.1 Diffusion of Thought

**[6] Diffusion of Thought: Chain-of-Thought Reasoning in Diffusion Language Models (2024)**

Jiacheng Ye et al.  
NeurIPS 2024.

[Paper](https://arxiv.org/abs/2402.07754)

This is probably the single most important paper for understanding the idea.

The authors introduce Diffusion of Thought (DoT), integrating diffusion language models with chain-of-thought reasoning.

Instead of generating reasoning steps strictly left-to-right, the model allows reasoning to evolve through the diffusion process.

The paper investigates:

- Multi-digit multiplication.
- Boolean logic.
- Grade-school mathematics.
- Self-correction.
- Self-consistency decoding.

It demonstrates that diffusion-based reasoning can benefit from additional computation and offers more flexibility in how intermediate reasoning develops.

**Connection to the proposed architecture:**

DoT establishes that diffusion can be used for reasoning rather than merely producing ordinary text.

However, it primarily investigates reasoning within a diffusion language model itself. It does not establish the proposed architecture of an independent diffusion model refining the working context of an otherwise autoregressive agent.

That distinction matters.

### 3.2 Diffusion Chain of Lateral Thought

**[7] Reinforcing the Diffusion Chain of Lateral Thought with Diffusion Language Models (DCoLT, 2025)**

Zemin Huang et al.  
NeurIPS 2025.

[Paper](https://arxiv.org/abs/2505.10446)

This is another particularly relevant paper.

DCoLT treats intermediate states in the reverse diffusion process as latent thinking actions.

Rather than treating reasoning as a strictly sequential chain of grammatically complete thoughts, it allows non-linear intermediate reasoning trajectories.

The authors use outcome-based reinforcement learning to optimise these trajectories.

They investigate both:

- SEDD, representing continuous-time discrete diffusion.
- LLaDA, representing masked discrete diffusion.

The reported experiments show improvements on mathematical reasoning and code-generation benchmarks.

**Connection to the proposed architecture:**

This supports the idea that intermediate diffusion states can be meaningful computational steps rather than simply incomplete text.

It also raises an interesting question: could an external diffusion model refine another model's reasoning trajectory without owning the entire reasoning process?

### 3.3 DiffuReason

**[8] DiffuReason: Enhancing Reasoning Ability for Diffusion Language Models via Monte Carlo Tree Search (2026)**

Yiping Song et al.  
ICML 2026.

[Paper](https://proceedings.mlr.press/v306/song26ab.html)

Introduces a search-based reasoning framework for diffusion language models.

The authors adapt Monte Carlo Tree Search to diffusion generation by treating intermediate thought blocks as searchable states.

The process includes:

- Selecting a promising reasoning state.
- Generating alternative candidates.
- Evaluating candidate outcomes.
- Revising unsatisfactory states.

**Connection to the proposed architecture:**

This demonstrates that diffusion-based reasoning can be combined with explicit evaluation and revision mechanisms.

It suggests that the diffusion model need not simply denoise towards a likely sequence. Its intermediate states can be evaluated and selectively improved.

---

## 4. LLM reflection, memory and context management

The second half of the proposed architecture is closely related to research into agent memory.

However, conventional agent memory systems generally focus on storing, retrieving, summarising and updating information. They do not typically use diffusion to iteratively refine an active reasoning representation.

### 4.1 Iterative refinement

**[9] Self-Refine: Iterative Refinement with Self-Feedback (2023)**

Aman Madaan et al.  
NeurIPS 2023.

[Paper](https://arxiv.org/abs/2303.17651)

Introduces a process in which an LLM:

1. Generates an initial output.
2. Critiques its output.
3. Produces a revised version.
4. Repeats the process.

The same LLM performs generation, feedback and refinement.

The paper demonstrates improvements across seven different tasks.

**Relevance:** An important baseline. Any diffusion-based refinement system should demonstrate advantages over conventional LLM-based iterative refinement.

### 4.2 Agent reflection

**[10] Reflexion: Language Agents with Verbal Reinforcement Learning (2023)**

Noah Shinn et al.

[Paper](https://arxiv.org/abs/2303.11366)

Introduces an agent architecture that uses verbal feedback to improve subsequent decisions.

Instead of updating model weights, the agent stores reflections in an episodic memory buffer.

This allows previous experiences to influence future behaviour.

**Relevance:** Supports the idea that an agent's working state and memory can be modified independently of its underlying model parameters.

It also provides a useful comparison for investigating whether diffusion-based refinement offers benefits over textual reflection.

### 4.3 Agent memory survey

**[11] A Survey on the Memory Mechanism of Large Language Model-based Agents (2025)**

Zeyu Zhang et al.  
ACM Transactions on Information Systems, 2025.

[Paper](https://doi.org/10.1145/3748302)

A comprehensive survey covering memory mechanisms in LLM-based agents.

It examines:

- Memory sources.
- Memory representations.
- Memory operations.
- Memory evaluation.
- The relationship between memory and agent self-evolution.

**Relevance:** Provides the broader architectural context for positioning diffusion refinement as a new kind of memory operation.

### 4.4 From Storage to Experience

**[12] From Storage to Experience: A Survey on the Evolution of LLM Agent Memory Mechanisms (ACL 2026)**

Jinghao Luo et al.  
Findings of ACL 2026.

[Paper](https://aclanthology.org/2026.findings-acl.2069/)

This survey proposes three stages of agent memory development:

1. **Storage:** Preserving interaction trajectories.
2. **Reflection:** Refining stored experiences.
3. **Experience:** Abstracting experiences into reusable knowledge.

It also discusses continual learning, long-range consistency and dynamic environments.

**Relevance:** Particularly useful for thinking about where diffusion-based refinement would sit within an evolving agent architecture.

It could potentially provide an additional mechanism between storing information and consolidating it into reusable knowledge.

### 4.5 Memory for Autonomous LLM Agents

**[13] Memory for Autonomous LLM Agents: Mechanisms, Evaluation, and Emerging Frontiers (2026)**

Pengfei Du.

[Paper](https://arxiv.org/abs/2603.07670)

Reviews memory systems through a write-manage-read framework.

It covers:

- Context compression.
- Retrieval-augmented memory.
- Reflective self-improvement.
- Hierarchical context management.
- Learned memory management.

It also discusses evaluation challenges, including contradiction handling, latency and trustworthy reflection.

**Relevance:** Useful for identifying practical implementation constraints and designing a meaningful experimental comparison.

---

## 5. What existing research does not yet establish

The papers above establish several individual capabilities:

| Capability                                      | Existing research    |
| ----------------------------------------------- | -------------------- |
| Iterative generation from noisy token sequences | D3PM, SEDD           |
| Diffusion-based chain-of-thought reasoning      | Diffusion of Thought |
| Non-linear intermediate reasoning trajectories  | DCoLT                |
| Search and revision of reasoning states         | DiffuReason          |
| Iterative feedback and output refinement        | Self-Refine          |
| Persistent agent reflection and memory          | Reflexion            |
| Memory organisation and management              | Agent memory surveys |

But these are not quite the same as the proposed architecture.

I would distinguish three things:

**A. Diffusion as the reasoning model**

The diffusion model performs the reasoning itself. This is the direction explored by Diffusion of Thought and DCoLT.

**B. Diffusion as a revision mechanism**

A diffusion model receives an existing reasoning representation and iteratively improves it.

**C. Diffusion as an external agent subsystem**

An autoregressive agent continues to investigate and make decisions, while an independent diffusion model maintains and refines the agent's evolving working representation.

B and C are the areas I would investigate most closely.

I would not claim that no one has attempted these combinations without a dedicated literature review. However, the papers above do not demonstrate the complete architecture being proposed here.

---

## 6. Proposed architecture

The system would have two primary models and an optional verification component.

### Autoregressive LLM / Agent

Responsible for:

- Reasoning.
- Investigation.
- Tool use.
- Decisions.
- Generating new information.

### Structured working representation

Maintains:

| Component              | Purpose                                         | Modification policy |
| ---------------------- | ----------------------------------------------- | ------------------- |
| Observations           | Original facts and tool outputs                 | Immutable           |
| Hypotheses             | Possible explanations                           | Revisable           |
| Evidence relationships | Connections between observations and hypotheses | Revisable           |
| Open questions         | Unresolved uncertainties                        | Revisable           |
| Reasoning state        | Current interpretation of the problem           | Revisable           |
| Plan                   | Intended actions and priorities                 | Revisable           |

### Diffusion refinement model

Responsible for:

- Iterative revision.
- Reorganisation.
- Consistency improvement.
- Hypothesis refinement.
- Updating relationships.
- Identifying uncertainty.

### Verification

Checks proposed changes against the original evidence.

The verifier could be a separate model, deterministic checks or a combination.

### Feedback loop

1. The LLM generates an intermediate reasoning state.
2. The state is passed to the diffusion model.
3. The diffusion model iteratively refines the representation.
4. A verifier evaluates proposed changes against the available evidence.
5. An accepted refinement becomes the LLM's updated working context.
6. The LLM continues reasoning using the revised context.
7. The process repeats as new information arrives.

### A potentially important design decision

Investigate whether the diffusion model should operate over:

1. Natural-language reasoning sequences.
2. Structured symbolic representations.
3. Continuous latent representations.
4. A hybrid representation.

An initial preference would be a hybrid representation.

Observations could be stored as immutable structured records, while hypotheses, evidence relationships and plans are represented in a form that the diffusion model can iteratively refine.

This avoids making the model responsible for reconstructing every detail of the agent's history.

---

## 7. Research questions worth pursuing

### Question 1: Can diffusion improve another model's reasoning?

Can an independently trained diffusion model improve the quality of an autoregressive LLM's subsequent reasoning by refining its intermediate representation?

This is the central hypothesis.

### Question 2: Can refinement happen asynchronously?

Can the diffusion model operate while the LLM continues investigating a task?

Would concurrent refinement improve performance, or would synchronisation and inference overhead outweigh the benefits?

### Question 3: Can the model learn what needs revising?

Instead of repeatedly refining the entire representation, could the diffusion model identify areas of uncertainty or inconsistency and selectively revise them?

This could make the system substantially more efficient.

### Question 4: Does latent refinement outperform textual refinement?

Would operating in a learned continuous representation provide better results than modifying ordinary text?

Diffusion-LM provides an interesting starting point for this question.

### Question 5: Can refinement improve long-horizon reasoning?

Would maintaining a continuously refined working representation help an agent across longer tasks involving multiple tool calls, changing hypotheses and accumulated evidence?

This is particularly interesting for coding agents and research agents.

---

## 8. Suggested experimental programme

Approach this incrementally.

| Experiment                 | Description                                         |
| -------------------------- | --------------------------------------------------- |
| 1. Baseline                | Ordinary autoregressive agent                       |
| 2. LLM reflection          | Agent with Self-Refine-style feedback               |
| 3. Context refinement      | Separate model revises the working representation   |
| 4. Diffusion refinement    | Discrete diffusion model revises the representation |
| 5. Latent refinement       | Diffusion operates on continuous representations    |
| 6. Asynchronous refinement | Diffusion and LLM operate concurrently              |

### Evaluation metrics

- Task completion accuracy.
- Correctness of subsequent decisions.
- Retention of important evidence.
- Unsupported claims introduced during refinement.
- Ability to correct earlier mistakes.
- Context size.
- Inference cost and latency.

The most important comparison is between conventional LLM reflection and diffusion-based refinement. Otherwise, any improvement could simply come from giving the system another opportunity to reconsider its work.

---

## 9. Recommended reading order

These are the six papers to prioritise.

1. **Diffusion of Thought**  
   https://arxiv.org/abs/2402.07754  
   Establishes diffusion-based reasoning and self-correction.

2. **DCoLT**  
   https://arxiv.org/abs/2505.10446  
   Investigates non-linear reasoning trajectories and optimisation of intermediate diffusion states.

3. **SEDD**  
   https://arxiv.org/abs/2310.16834  
   Understand the underlying discrete diffusion approach.

4. **D3PM**  
   https://arxiv.org/abs/2107.03006  
   Understand the mathematics of different discrete corruption processes.

5. **From Storage to Experience**  
   https://aclanthology.org/2026.findings-acl.2069/  
   Understand how current research approaches evolving agent memory.

6. **Self-Refine**  
   https://arxiv.org/abs/2303.17651  
   Establish a conventional iterative-refinement baseline.

---

## 10. Overall hypothesis and potential contribution

The broader proposition is that autoregressive generation and diffusion-based refinement might serve complementary computational roles within an agent.

Autoregressive models are effective at generating sequential information, making decisions and interacting with external environments.

Diffusion models offer an alternative mechanism for iteratively revising representations, including representations that do not need to be interpreted as complete natural-language sequences at every intermediate step.

Combining them could produce an architecture in which an agent's working representation is continuously improved rather than merely appended to, summarised or periodically reconstructed.

The proposed research contribution would be to investigate whether diffusion-based refinement can improve the quality, consistency and usefulness of an autoregressive agent's evolving working state.

**The key distinction:** The diffusion model isn't necessarily trying to become a better reasoner than the LLM. It is trying to give the LLM a better representation to reason with.

That is the hypothesis worth testing.

---

## 11. References

1. Austin et al. (2021), _Structured Denoising Diffusion Models in Discrete State-Spaces_.
2. Li et al. (2022), _Diffusion-LM Improves Controllable Text Generation_.
3. Lou et al. (2024), _Discrete Diffusion Modeling by Estimating the Ratios of the Data Distribution_.
4. de Groot et al., _A Survey of Discrete Diffusion for Text and Genomic Sequence Generation_.
5. Li et al. (2026), _An Overview of Discrete Diffusion Models in Natural Language Processing_.
6. Ye et al. (2024), _Diffusion of Thought: Chain-of-Thought Reasoning in Diffusion Language Models_.
7. Huang et al. (2025), _Reinforcing the Diffusion Chain of Lateral Thought with Diffusion Language Models_.
8. Song et al. (2026), _DiffuReason: Enhancing Reasoning Ability for Diffusion Language Models via Monte Carlo Tree Search_.
9. Madaan et al. (2023), _Self-Refine: Iterative Refinement with Self-Feedback_.
10. Shinn et al. (2023), _Reflexion: Language Agents with Verbal Reinforcement Learning_.
11. Zhang et al. (2025), _A Survey on the Memory Mechanism of Large Language Model-based Agents_.
12. Luo et al. (2026), _From Storage to Experience: A Survey on the Evolution of LLM Agent Memory Mechanisms_.
13. Du (2026), _Memory for Autonomous LLM Agents: Mechanisms, Evaluation, and Emerging Frontiers_.
