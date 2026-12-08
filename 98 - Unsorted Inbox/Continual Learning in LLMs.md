# Continual Learning in LLMs: Test-Time Training, Persistent Memory and Wake/Sleep Architectures

## 1. The problem: Why don't LLMs learn continuously?

Most production LLMs operate using a relatively static architecture:

1. A model is trained on a large dataset.
    
2. Its weights are frozen and deployed.
    
3. New information is supplied through the context window, external memory or retrieval.
    
4. When the conversation ends, the model's immediate contextual understanding is discarded unless it has been stored elsewhere.
    

This creates a fundamental limitation: **the model can use new information without necessarily learning from it.**

For example, if an agent repeatedly makes the same mistake, we can tell it to avoid that mistake, store a memory, or modify its system prompt. But none of these necessarily change the model's underlying behaviour.

What we ideally want is a model that:

- Learns new facts and concepts through interaction.
    
- Adapts its behaviour based on experience.
    
- Remembers corrections and lessons across sessions.
    
- Develops increasingly useful internal representations.
    
- Retains existing capabilities while acquiring new ones.
    
- Can distinguish temporary information from knowledge worth retaining.
    

This is the problem of **continual learning**.

### The central difficulty: Catastrophic forgetting

When neural networks learn new information by updating their weights, they can unintentionally overwrite representations needed for previously learned tasks.

This is called catastrophic forgetting.

For example:

- A model learns how to write good code.
    
- It is subsequently fine-tuned on a large collection of conversational examples.
    
- Its conversational behaviour improves, but its coding ability deteriorates.
    

The problem becomes particularly difficult when updates happen continuously, with relatively small and noisy datasets.

There are also security implications. If multiple users contribute to the same continuously updated model, malicious or incorrect inputs could influence its behaviour for everyone.

Consequently, there is a distinction between:

- Learning temporarily during inference.
    
- Learning persistently across sessions.
    
- Learning globally across users.
    

These are three different engineering problems.

---

## 2. Two different kinds of looping

An important distinction when investigating newer model architectures is that not all forms of recurrence are doing the same thing.

### 2.1 Depth looping: Repeated computation

A looped transformer can reuse the same neural network layers multiple times during the processing of a token.

Instead of passing through a sequence of unique layers, the model repeatedly applies some of the same layers.

Conceptually:

```
Input
  |
  v
Layer A
  |
  v
Layer B
  |
  v
Layer C
  |
  +----> Layer B
  |          |
  |          v
  +----> Layer B
  |          |
  |          v
  +----> Layer B
  |
  v
Output
```

The weights remain frozen. The model is performing additional computation, not learning new parameters.

This can give a model greater effective computational depth without requiring an equivalent number of unique layers.

Examples:

- **Inkling 2 Mini:** Reuses layers 6–17 three times, with learned message passing between passes.
    
- **Huginn:** Explores recurrent depth and repeated computation.
    
- **Ouro:** Another example of research into recurrent computation.
    

The important property is that the model can refine its internal representations through repeated computation without changing its underlying weights.

This is useful for deeper reasoning, but it does not provide persistent learning.

### 2.2 Test-Time Training: Learning while processing information

Test-Time Training (TTT) introduces a different mechanism.

Instead of simply passing information through frozen layers, the model updates a subset of its parameters while processing incoming information.

These adaptable parameters are commonly called **fast weights**.

A simplified example:

```
Incoming information
        |
        v
   Frozen model
        |
        v
  Learning objective
        |
        v
 Update fast weights
        |
        v
 Updated memory state
        |
        v
 Continue processing
```

The model effectively learns from the information it is currently processing.

For example, when reading a long document, it could use gradient updates to encode useful information into a compact set of parameters rather than relying entirely on an increasingly large KV cache.

The distinction:

|Property|Depth looping|Test-Time Training|
|---|---|---|
|Repeated computation|Yes|Often|
|Updates model weights|No|Yes, selected weights|
|Learns from incoming data|Not inherently|Yes|
|Can improve computation|Yes|Yes|
|Can encode new information|Through ordinary context/state|Into adaptable parameters|

These approaches are not mutually exclusive. A model could combine recurrent computation with test-time learning.

---

## 3. Research architectures exploring test-time learning

### 3.1 Titans: Learning to Memorise at Test Time

**Google Research, 2025**

[Paper: Titans – Learning to Memorize at Test Time](https://research.google/pubs/titans-learning-to-memorize-at-test-time/)

Titans introduces a neural long-term memory module that learns to store information while processing a sequence.

Traditional transformer attention provides access to information within the context window. Titans supplements this with a neural memory that can compress and retain information from earlier parts of a sequence.

One interesting aspect is how it determines what to remember.

Its memory updates are influenced by the _surprise_ of incoming information. Unexpected information receives greater priority for memorisation.

This is useful because not every incoming token is equally valuable.

The architecture effectively combines:

- Attention for accurate access to recent context.
    
- Neural memory for compressing historical information.
    
- Test-time updates to the memory parameters.
    

The important distinction is that Titans' neural memory is not simply the same thing as permanently updating the underlying language model.

It is a separate memory mechanism whose state can be carried through a sequence.

**Why it matters:** It demonstrates how a model can learn to compress incoming information into a learned memory representation rather than relying exclusively on context windows.

### 3.2 Hope: Self-modifying recurrent architectures

**Google Research, 2025**

[Paper and explanation: Introducing Nested Learning](https://research.google/blog/introducing-nested-learning-a-new-ml-paradigm-for-continual-learning/)

Hope builds on Titans and Google's broader Nested Learning paradigm.

The central idea of Nested Learning is that a model can be understood as a collection of interconnected learning processes operating at different timescales.

Different components have different update frequencies and learning objectives.

Hope extends this idea through a self-modifying recurrent architecture.

Rather than having one fixed memory update mechanism, it uses a recurrent process that can optimise its own memory through nested learning loops.

It also introduces Continuum Memory Systems (CMS), which provide a hierarchy of memory mechanisms operating at different timescales.

Conceptually:

|Timescale|Purpose|
|---|---|
|Fast|Adapt to immediate incoming information|
|Intermediate|Retain and integrate information over longer sequences|
|Slow|Preserve more stable representations|

The key insight is that learning does not need to happen at one uniform rate.

Some information should be incorporated immediately. Other information should be consolidated more gradually.

**Why it matters:** Hope explores architectures where learning and memory management are intrinsic parts of the model, rather than external systems bolted onto an otherwise static LLM.

### 3.3 TTT-E2E: End-to-End Test-Time Training

**Stanford, NVIDIA and collaborators, 2025–2026**

[Paper: End-to-End Test-Time Training for Long Context](https://arxiv.org/abs/2512.23675)

[Official implementation](https://github.com/test-time-training/e2e)

TTT-E2E approaches long-context modelling as a continual learning problem.

Rather than relying entirely on attention to retain information, the model trains itself on the incoming context using next-token prediction.

As it reads a document, it updates its weights to compress information from that document into a learned representation.

The architecture uses:

- A transformer with sliding-window attention.
    
- Test-time gradient updates.
    
- Meta-learning during training to prepare the model for effective adaptation at inference time.
    

The researchers demonstrated this with models up to 3B parameters.

Their reported results included:

- Performance scaling with context length similarly to full attention.
    
- Approximately 2.7× faster inference than full attention at 128K context on an NVIDIA H100.
    
- Constant inference latency with respect to context length, similar to recurrent architectures.
    

Importantly, this is not simply an ordinary transformer performing one forward pass. The model performs learning updates while processing the context.

However, its primary objective is long-context modelling. It should not automatically be interpreted as a general-purpose agent that develops persistent memories and behavioural preferences across unrelated conversations.

The official implementation is particularly interesting because it includes model checkpoints and training code.

**Why it matters:** TTT-E2E demonstrates that updating model parameters during inference can be a practical alternative to continually expanding attention-based context.

### 3.4 In-Place Test-Time Training

**2026**

[Paper: In-Place Test-Time Training](https://arxiv.org/abs/2604.06169)

In-Place TTT attempts to make test-time learning easier to integrate into existing pretrained LLMs.

Rather than requiring an entirely new architecture, it repurposes the final projection matrix of standard transformer MLP blocks as adaptable fast weights.

This is significant because it potentially allows existing pretrained checkpoints to gain test-time learning capabilities without having to retrain the entire model from scratch.

The researchers also introduce a learning objective specifically designed around next-token prediction.

Their experiments include a 4B-parameter model processing contexts up to 128K tokens.

**Why it matters:** This is one of the more interesting directions for experimenting with test-time learning on existing open-weight models.

### 3.5 Test-Time Compiled Loops (TTCL)

A related research direction described in the original overview is Test-Time Compiled Loops.

The proposed idea combines two mechanisms:

1. A recurrent transformer that repeatedly applies shared layers.
    
2. Test-time learning that produces a small task-specific adapter from examples.
    

The adapter is then incorporated into the recurrent computation, allowing subsequent passes to use the newly acquired task information.

Conceptually:

```
Few-shot examples
       |
       v
 Learn task adapter
       |
       v
 Recurrent transformer
       |
       +----> Recurrent pass
       |            |
       |            v
       +----> Recurrent pass
                    |
                    v
                  Output
```

This would combine the computational benefits of depth looping with the adaptability of test-time training.

**Research qualification:** The exact TTCL reference and implementation should be verified before treating this as an established architecture. The description is a useful conceptual direction, but should not be confused with a verified implementation.

---

## 4. Comparing the architectures

|Architecture|Recurrent depth|Test-time updates|Main purpose|
|---|---|---|---|
|Inkling 2 Mini|Yes|No|Additional computation|
|Huginn|Yes|No|Recurrent computation|
|Titans|Memory recurrence|Yes|Long-term sequence memory|
|Hope|Self-modifying recurrence|Yes|Multi-timescale learning|
|TTT-E2E|Learning loop|Yes|Long-context modelling|
|In-Place TTT|Depends on backbone|Yes|Adapt existing LLMs|
|TTCL|Yes|Yes, as proposed|Task adaptation through recurrent computation|

One important caveat: the presence of test-time updates does not automatically mean that a model retains those updates across reboots, users or independent conversations.

That depends on how its fast-weight state is stored, restored and managed.

---

# 5. Building a model that learns permanently: Wake/Sleep

The research above explores ways of learning during inference. However, there is a more immediately practical approach for building a locally hosted agent that improves over time.

Rather than updating the model continuously, separate learning into two phases:

- **Wake:** Interact with the world and accumulate experiences.
    
- **Sleep:** Review, consolidate and incorporate useful experiences into the model.
    

This is inspired by complementary learning systems in neuroscience, where short-term memory and longer-term knowledge consolidation are handled differently.

Google Research has also explored this directly in its 2026 Sleep Framework.

[Google Research: The Sleep Framework](https://research.google/blog/the-sleep-framework-a-new-way-for-llms-to-retain-knowledge-in-continual-learning/)

### 5.1 Wake phase: Live interaction

During normal operation, the model remains frozen.

Instead of immediately modifying its core weights, the system captures useful information externally.

Possible sources include:

- User corrections.
    
- Explicitly stated preferences.
    
- Successful and unsuccessful tool executions.
    
- Repeated behavioural patterns.
    
- New facts and concepts.
    
- Documents and other reference material.
    
- Lessons learned from previous tasks.
    

This information can be stored in:

- A vector database.
    
- A structured knowledge graph.
    
- A conventional database.
    
- A memory system such as Letta or Mem0.
    
- Session-scoped fast weights.
    

The important point is that the system captures information without risking immediate corruption of the underlying model.

Not everything should become a permanent memory. Experiences need to be evaluated for reliability, usefulness and relevance.

### 5.2 Sleep phase: Consolidation

During idle periods, the system reviews accumulated experiences and decides what should become longer-term knowledge.

A possible pipeline:

```
       Accumulated experiences
                 |
                 v
          Extract useful facts
                 |
                 v
        Generate learning examples
                 |
                 v
          Verify and filter data
                 |
                 v
       Build training dataset
                 |
                 v
       Train a small LoRA adapter
                 |
                 v
        Evaluate against baseline
                 |
          +------+------+
          |             |
       Improved      Degraded
          |             |
          v             v
       Promote       Reject
       adapter       update
          |
          v
    Persistent model
```

The process might run overnight, when the local GPU is otherwise idle.

Rather than updating the full model, it trains a relatively small Low-Rank Adaptation (LoRA) adapter.

This provides a more manageable way of incorporating new information into the model's parameters.

### 5.3 LoRA: Persistent learning without retraining everything

LoRA (Low-Rank Adaptation) is a parameter-efficient fine-tuning technique.

Instead of modifying all the original model weights, it introduces small additional matrices that modify the behaviour of selected layers.

Conceptually:

```
             Original weights
                   |
                   v
              Base model
                   |
                   +
                   |
             LoRA adapter
                   |
                   v
              Final output
```

The original model remains unchanged, while the adapter provides additional learned behaviour.

Advantages:

- Much smaller training requirements than full fine-tuning.
    
- Adapter weights can be saved independently.
    
- Different adapters can be maintained for different purposes.
    
- The base model can remain untouched.
    
- Adapters can potentially be rolled back or replaced.
    

A persistent adapter file means the learned update survives a restart.

However, simply training a new LoRA every night is not enough to guarantee continual learning. Sequential fine-tuning can still cause forgetting within the adapter itself.

This is why the consolidation strategy matters.

### 5.4 Replay buffers

One technique for reducing catastrophic forgetting is experience replay.

Instead of training exclusively on the latest experiences, the training dataset includes a selection of older examples.

For example:

- 80–90% recent, verified experiences.
    
- 10–20% replay examples from earlier training data.
    

The replay examples remind the model of previously learned behaviours.

The exact proportions should be treated as experimental parameters, not universal recommendations.

Other approaches include:

- Experience prioritisation.
    
- Regularisation against important existing parameters.
    
- Maintaining separate adapters for different knowledge domains.
    
- Periodically evaluating older capabilities.
    
- Training against a fixed regression benchmark.
    

### 5.5 Multiple adapters and orthogonal learning

Another approach is to avoid forcing every new learning experience into one shared adapter.

Instead, maintain separate adapter slots.

For example:

```
Base model
    |
    +-- Programming adapter
    |
    +-- User preferences adapter
    |
    +-- Domain knowledge adapter
    |
    +-- Behavioural adaptation adapter
```

This reduces interference between different kinds of learning.

One relevant research direction is **ProCL (Program Memory LoRA)**.

[Paper: Continual Fine-Tuning of Large Language Models via Program Memory](https://aclanthology.org/2026.findings-emnlp.1048/)

ProCL introduces structured program-memory slots for LoRA adapters. The goal is to allow related inputs to reuse existing adapter capacity while reserving other capacity for future learning.

This is particularly interesting for long-running agents because it explores how adapters can accumulate knowledge without every update overwriting the previous one.

---

# 6. SEAL: Letting the model decide how to learn

**MIT, NeurIPS 2025**

[Paper: Self-Adapting Language Models](https://arxiv.org/abs/2506.10943)

[GitHub implementation](https://github.com/Continual-Intelligence/SEAL)

SEAL (Self-Adapting LLMs) explores an interesting alternative to simply collecting interaction logs and fine-tuning on them.

Instead, the model generates its own instructions for how it should learn.

This process is called a _self-edit_.

When given new information, the model generates:

- Synthetic training examples.
    
- Alternative representations of the information.
    
- Logical implications.
    
- Instructions for restructuring the knowledge.
    
- Training hyperparameters and update directives.
    

The system then uses these self-edits to perform supervised fine-tuning.

A reinforcement learning process trains the model to generate effective self-edits, using the performance of the updated model as the reward signal.

### Example

Imagine an agent encounters a new programming library.

A naive approach might simply fine-tune on the documentation.

SEAL's approach is more deliberate:

1. Read the documentation.
    
2. Identify important concepts.
    
3. Generate questions and answers about those concepts.
    
4. Generate examples demonstrating how the library works.
    
5. Identify relationships and implications.
    
6. Produce instructions for the training process.
    
7. Fine-tune the model on the generated material.
    
8. Evaluate whether the updated model has actually improved.
    

The important idea is that the model participates in deciding what information should be learned and how it should be represented.

**Why it matters:** Raw conversation logs are not necessarily good training data. A model that can transform experiences into useful learning examples may acquire knowledge more effectively.

SEAL is particularly interesting for agents that encounter new concepts and need to turn those experiences into durable knowledge.

---

# 7. Multi-timescale memory: A possible architecture for a continuously learning agent

The most interesting architectural direction is probably combining several different learning timescales.

Rather than treating all memory as one database or one set of model weights, divide it into different layers.

A potential design:

```
                Incoming interaction
                         |
                         v
              +--------------------+
              |    Working memory  |
              |                    |
              | Current context    |
              | Temporary state    |
              +--------------------+
                         |
                         v
              +--------------------+
              |    Fast learning   |
              |                    |
              | Fast weights       |
              | Immediate updates  |
              +--------------------+
                         |
                         v
              +--------------------+
              |   Episodic memory  |
              |                    |
              | Experiences        |
              | Corrections        |
              | Tool outcomes       |
              +--------------------+
                         |
                         v
                 Sleep consolidation
                         |
                         v
              +--------------------+
              |  Semantic memory   |
              |                    |
              | Generalised facts  |
              | Learned concepts   |
              | Persistent LoRAs    |
              +--------------------+
                         |
                         v
              +--------------------+
              |   Stable weights   |
              |                    |
              | Core capabilities  |
              | General reasoning  |
              +--------------------+
```

These layers have different responsibilities.

|Layer|What it stores|Update frequency|
|---|---|---|
|Working memory|Current task and context|Continuously|
|Fast weights|Recently acquired information|During inference|
|Episodic memory|Individual experiences|Continuously|
|Semantic memory|Consolidated knowledge|Periodically|
|Stable weights|Core model capabilities|Rarely|

This resembles the separation between short-term and long-term memory in cognitive architectures.

It also provides a useful framework for thinking about how a persistent AI agent might develop over time.

### An important distinction

Not everything needs to be encoded into neural weights.

Some information is better stored explicitly.

For example:

- A user's name is better stored as a structured fact.
    
- A detailed conversation is better stored as an episode.
    
- A programming lesson might be better incorporated into an adapter.
    
- A general reasoning improvement might justify changes to model parameters.
    

The goal should not be to turn every memory into weights. It should be to identify which representation is most appropriate for each type of information.

---

# 8. Comparing practical continual learning approaches

|Approach|Persistent across restarts|Forgetting risk|Engineering effort|
|---|---|---|---|
|External memory (Letta / Mem0)|Yes|Very low for stored records|Low|
|Wake/Sleep + LoRA|Yes|Moderate, mitigated with replay|Medium|
|SEAL|Yes|Moderate|Medium–high|
|Multiple adapter slots / ProCL|Yes|Reduced interference|High|
|Titans / Hope|Depends on memory-state persistence|Architecture-dependent|High|
|TTT-E2E|Depends on saved fast-weight state|Context-dependent|High|
|In-Place TTT|Depends on fast-weight persistence|Context-dependent|High|

A few qualifications:

- External memory does not modify the model's underlying capabilities. It gives the model information to retrieve.
    
- LoRA makes persistent parameter updates possible, but does not inherently solve catastrophic forgetting.
    
- SEAL explores self-directed learning, but does not eliminate the need for evaluation and safeguards.
    
- Titans and Hope provide architectural approaches to memory and learning, rather than turnkey persistent personal-agent systems.
    
- TTT-E2E primarily addresses long-context processing. Its fast-weight state should not be assumed to be a general-purpose cross-session memory.
    

---

# 9. A practical experimental direction

For an existing locally hosted open-weight model, the most accessible starting point is a Wake/Sleep architecture.

It avoids the need to train a completely new model architecture while still allowing genuine parameter updates.

A possible experimental setup:

### Wake

- Run a frozen base model.
    
- Maintain an external episodic memory.
    
- Capture corrections, experiences and useful information.
    
- Distinguish explicitly verified facts from model-generated interpretations.
    
- Record successful and unsuccessful outcomes.
    

### Consolidation

- Periodically review accumulated experiences.
    
- Extract generalisable lessons.
    
- Generate synthetic training examples.
    
- Remove duplicate, contradictory and low-confidence information.
    
- Preserve a replay dataset of previous learning.
    

### Sleep

- Train a LoRA adapter using the curated dataset.
    
- Evaluate it against the previous adapter and base model.
    
- Run regression tests for existing capabilities.
    
- Reject updates that introduce unacceptable regressions.
    
- Save successful adapters as versioned checkpoints.
    

### Evaluation

Track whether the model is actually getting better.

Useful metrics include:

- Retention of previously learned facts.
    
- Accuracy on newly introduced information.
    
- Ability to apply previous corrections.
    
- Generalisation to unfamiliar examples.
    
- Regression on existing capabilities.
    
- Consistency across independent conversations.
    

The most important evaluation is not whether the model can reproduce something it has memorised.

It is whether it can **apply what it has learned in a new situation**.

---

# 10. Research directions and references

These are the particularly interesting areas to investigate further.

|Research|What to investigate|
|---|---|
|[Titans](https://research.google/pubs/titans-learning-to-memorize-at-test-time/)|Surprise-based neural memory and fast-weight updates|
|[Nested Learning / Hope](https://research.google/blog/introducing-nested-learning-a-new-ml-paradigm-for-continual-learning/)|Multi-timescale learning and self-modifying architectures|
|[TTT-E2E](https://github.com/test-time-training/e2e)|Practical test-time training implementation|
|[In-Place TTT](https://arxiv.org/abs/2604.06169)|Adapting existing pretrained transformer checkpoints|
|[SEAL](https://github.com/Continual-Intelligence/SEAL)|Model-generated learning examples and self-directed fine-tuning|
|[ProCL](https://aclanthology.org/2026.findings-emnlp.1048/)|Persistent adapter memory and reduced forgetting|
|[Sleep Framework](https://research.google/blog/the-sleep-framework-a-new-way-for-llms-to-retain-knowledge-in-continual-learning/)|Wake/sleep learning, consolidation and model expansion|

## 11. Overall takeaway

There are several distinct approaches to making models learn beyond their original training:

1. **External memory:** Store and retrieve information without changing model weights.
    
2. **Test-time training:** Update fast weights while processing incoming information.
    
3. **Continual fine-tuning:** Periodically incorporate new knowledge into persistent model parameters.
    
4. **Multi-timescale architectures:** Build models with different memory systems and update frequencies.
    
5. **Self-directed learning:** Let models generate and evaluate their own training material.
    

These approaches are complementary rather than competing.

A particularly promising direction is combining them:

- Fast memory for immediate adaptation.
    
- Episodic memory for preserving experiences.
    
- A sleep process for extracting useful lessons.
    
- LoRA or specialised adapters for persistent behavioural and knowledge updates.
    
- A stable base model to preserve general capabilities.
    

The interesting question is no longer simply how to give an LLM a larger memory.

It is how to build a system that can decide what to remember, what to learn from, what to consolidate, and what to leave behind.

That is a substantially more interesting problem than simply extending a context window.