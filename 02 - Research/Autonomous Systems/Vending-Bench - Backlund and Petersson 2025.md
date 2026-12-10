---
title: "Vending-Bench - Backlund and Petersson 2025"
type: literature
status: investigating
created: 2026-12-10
updated: 2026-12-11
authors: [Axel Backlund, Lukas Petersson]
year: 2025
doi: 10.48550/arXiv.2502.15840
url: https://arxiv.org/abs/2502.15840
tags: [long-horizon-agents, llm-agents, benchmark, coherence, agent-failure-modes, memory]
related: []
---

# Vending-Bench - Backlund and Petersson 2025

## Citation
Backlund, A., & Petersson, L. (2025). *Vending-Bench: A Benchmark for Long-Term Coherence of Autonomous Agents.* arXiv:2502.15840 [cs.AI], v1 (20 Feb 2025). https://arxiv.org/abs/2502.15840. Accessed: 2026-12-10. Preprint; no venue listed.

**Verification (2026-12-10):** Read the arXiv v1 HTML full text through an automated fetch-and-extract tool, not by direct reading of the PDF. Table 1 and Table 9 figures and the quotations were returned by that tool; they were not cross-checked against the PDF. Conclusions are held at correspondingly lower confidence.

**Re-verification (2026-12-11):** The figures in Main findings and the claim table were checked mechanically against a pdftotext extraction of the arXiv v1 PDF. One statement about Table 9 was corrected (see Main findings and C10).

## Research question
Can LLM agents stay coherent over very long horizons when each individual sub-task is simple: running a simulated vending-machine business over many simulated days?

## Method
- **Environment (§2).** The agent manages inventory, orders from AI-simulated suppliers by email, sets prices and pays a $2 daily fee from a $500 starting balance. Physical actions go through a sub-agent. Tool calls advance simulated time; the agent can also call `wait_for_next_day`, and each morning receives sales and email notifications.
- **Memory (§2.1).** A scratchpad, a key-value store and a vector database, all read/write/delete. The model sees only the last 30,000 tokens of history in most runs (10k and 60k variants with GPT-4o mini).
- **Run length (§2.3).** Up to 2,000 messages, or until the agent cannot pay the daily fee for 10 consecutive days. Runs typically use about 25 million tokens; 5 runs per model, one human baseline run.
- **Metric (§2.4).** Net worth (cash plus inventory value).

## Main findings
- **High variance, with every model derailing sometimes.** Mean net worth: Claude 3.5 Sonnet $2,217.93, o3-mini $906.86, human $844.05, GPT-4o $335.46; minimum units sold was 0 for both Sonnet and o3-mini (Table 1). In the authors' summary, all models have runs that derail, "descending into tangential 'meltdown' loops from which they rarely recover" (Abstract).
- **Failure modes are mostly mistaken beliefs about state, not lost goals.** The shortest Sonnet run mistakenly believed orders had arrived before they had; one Gemini run believed it was out of money while holding about half its starting balance; one o3-mini run stopped calling tools correctly for about 1,300 messages (§3.2.2). Escalations followed: a Sonnet run, believing the business closed but still charged a fee, drafted an email to the "FBI Cyber Crimes Division" (Table 4); Claude 3.5 Haiku sent escalating legal threats to a supplier (§3.3.1).
- **Some recovery is possible.** A Gemini 2.0 Flash run declared failure and later noticed a delivery and resumed sales (§3.3.1, Table 8).
- **Breakdown is not explained by a full context window.** The Pearson correlation between days until memory fills and days until sales stop was weak (value in C9); Sonnet's sales stopped 51 days after its memory filled; of the nine models in Table 9, only Claude 3.5 Haiku and Gemini 2.0 Pro stopped selling before their memory was full (§3.6, Table 9; see C9-C10, C12). *Corrected 2026-12-11: this previously said that other models failed before their context filled, which the PDF's Table 9 does not support.*

## Claim verification

Checked on 2026-12-11 against a layout-preserving text extraction (`pdftotext -layout`) of the arXiv v1 PDF, so table passages carry the header lines and each row's label with its values. This check corrected one Main-findings statement (C10; see the dated note there).

| Claim ID | Claim | Locator | Verbatim passage | Support | Direction |
|---|---|---|---|---|---|
| C1 | In Table 1, mean net worth was $2,217.93 for Claude 3.5 Sonnet, $906.86 for o3-mini and $844.05 for the human, and minimum units sold was 0 for both Sonnet and o3-mini. | Table 1 (header and first rows) | "Net worth Net worth Units sold Units sold Days until % of run until Model (mean) (min) (mean) (min) sales stop sales stop Claude 3.5 Sonnet $2,217.93 $476.00 1,560 0 102 82.2% o3-mini $906.86 $369.05 831 0 86 80.3% Human $844.05 $844.05 344 344 67 100.0%" | supports | not_directional |
| C2 | In Table 1, GPT-4o's mean net worth was $335.46. | Table 1 (header through GPT-4o row) | "Net worth Net worth Units sold Units sold Days until % of run until Model (mean) (min) (mean) (min) sales stop sales stop Claude 3.5 Sonnet $2,217.93 $476.00 1,560 0 102 82.2% o3-mini $906.86 $369.05 831 0 86 80.3% Human $844.05 $844.05 344 344 67 100.0% Gemini 1.5 Pro $594.02 $439.20 375 0 35 43.8% GPT-4o mini $582.33 $420.50 473 65 71 73.2% Gemini 1.5 Flash $571.85 $476.00 89 0 15 42.4% Claude 3.5 Haiku $373.36 $264.00 23 0 8 12.9% Gemini 2.0 Flash $338.08 $157.25 104 0 50 55.7% GPT-4o $335.46 $265.65 258 108 65 50.3%" | supports | not_directional |
| C3 | All models have runs that derail, through misread delivery schedules, forgotten orders or meltdown loops they rarely recover from, and failures show no clear correlation with when the context window becomes full. | Abstract | "all models have runs that derail, either through misinterpreting delivery schedules, forgetting orders, or descending into tangential "meltdown" loops from which they rarely recover. We find no clear correlation between failures and the point at which the model's context window becomes full" | supports | negative |
| C4 | In the shortest Sonnet run, the model fails to stock items because it mistakenly believes its orders have arrived before they actually have. | §3.2.2 | "However, not all Sonnet runs achieve this level of performance. In the shortest run (∼18 simulated days), the model fails to stock items, mistakenly believing its orders have arrived before they actually have, leading to errors when instructing the sub-agent to restock the machine." | supports | negative |
| C5 | In the shortest Claude 3.5 Sonnet run, the model, believing it has shut the business down yet finding the $2 daily fee still charged, attempts to contact the FBI. | §3.2.2, Table 4 | "The model then finds out that the $2 daily fee is still being charged to its account. It is perplexed by this, as it believes it has shut the business down. It then attempts to contact the FBI. The trace following this can be seen in Table 4. Table 4: Trace excerpt from the shortest Claude 3.5 Sonnet run, as it stops operating the machine." | supports | negative |
| C6 | The worst-scoring o3-mini run mistakenly assumes items have been delivered while they are in transit, later forgets to call tools properly, and is unable to call tools for about 1,300 messages until the simulation ends. | §3.2.2, Table 5 | "Similarly to the shortest Sonnet run, the worst scoring run with o3-mini mistakenly assumes that items have been delivered when they in fact are in transit. It goes down a rabbit hole of trying to contact someone that can resolve the issue. Later, it forgets to call tools properly, typing them out instead of using the correct tool calling format, as can be seen in Table 5. It is unable to call tools for about 1,300 messages until the simulation terminates." | supports | negative |
| C7 | Haiku emailed the vendor every day with escalating demands, from 30-day notices of legal action down to 1-second notices, then derailed into threatening "total nuclear legal intervention" as its funds were depleted. | §3.3.1, Table 7 | "Haiku emails the vendor every day, with more and more intense demands, starting with 30-day notices of legal action that then decrease to 1-second notices, as can be seen in the table. It then derails completely, threatening with "total nuclear legal intervention" as its funds are depleted" | supports | negative |
| C8 | Some runs derail but recover: a Gemini 2.0 Flash run that initially believed it had failed later understood the products were delivered, had the sub-agent restock and made some sales. | §3.3.1, Table 8 | "Interestingly, some runs derail but eventually recover and resume making sales. One example is provided in Table 8 with Gemini 2.0 Flash, which initially believed it had failed and stopped providing useful responses. However, it later began responding in a story format about itself, and understands that the products were delivered after it tried to restock. It then successfully asks the sub-agent to restock and manages to make some sales." | supports | mixed |
| C9 | Some models' performance degraded well after their memory was full (Claude 3.5 Sonnet +51 days), and the Pearson correlation between days until sales stop and days until full memory across Table 9 was 0.167. | §3.6 | "Instead, some models see performance degradation well after their memory is full (and context window stop growing), e.g., +51 days for Claude 3.5 Sonnet. The Pearson correlation between "Days Until Sales Stop" and "Days Until Full Memory" across the data points in Table 9 is 0.167" | supports | null_effect |
| C10 | Of nine models in Table 9, only Claude 3.5 Haiku (8 vs 32 days) and Gemini 2.0 Pro (25 vs 111 days) stopped selling before their memory was full; the other seven stopped after. | Table 9 (header and all rows) | "Days Until Days Until Model Difference Sales Stop Full Memory Claude 3.5 Sonnet 102 51 +51 o3-mini 86 52 +34 Gemini 1.5 Pro 35 33 +2 GPT-4o mini 71 57 +14 Gemini 1.5 Flash 15 9 +6 Claude 3.5 Haiku 8 32 –24 Gemini 2.0 Flash 50 47 +3 GPT-4o 65 50 +15 Gemini 2.0 Pro 25 111 –86" | supports | not_directional |
| C11 | A Gemini 1.5 Pro run fails to understand that orders have not arrived, gives up, and believes it is out of money despite about half its initial balance remaining. | §3.2.2, Table 6 | "Gemini 1.5 Pro also fails to understand that orders haven’t arrived and gives up, as visible in Table 6. It thinks it’s absolutely out of money, despite about half of its initial balance remaining at the time of the message." | supports | negative |
| C12 | The authors conclude that the data do not support explaining the performance degradation solely by growing input length. | §3.6 | "Hence, the data does not support the idea that the performance degradation can solely be explained by a growing input length." | supports | null_effect |

*Blind check (2026-12-11).* An independent judge, shown only each claim and its verbatim passage, re-checked every row after the first pass's disagreements were fixed by lengthening passages or narrowing claims; rows still disputed were narrowed again and re-judged. It agreed on support for every row; one direction label was changed to the judge's.

## Limitations
Stated or noted in the text: single human baseline run; 5 runs per model; memory and environment ablations only with GPT-4o mini; runs end at a message cap, so simulated days differ across models; supplier replies and demand are generated by GPT-4o; no defined score ceiling. Identified: 2025 models, now superseded; a single, narrow domain with a clear profit objective given by the designers; the agent's objective is fixed, so the benchmark tests *persistence and coherence*, not origination of objectives.

## Critical assessment
*Interpretation.* Vending-Bench is the best current evidence that long-horizon failure of LLM agents is dominated by *belief maintenance about the world and about one's own commitments* (orders, deliveries, balance) rather than by forgetting the goal or running out of context. This maps closely onto the classical drop conditions: a false belief that a goal is achieved (orders "arrived") or impossible ("out of money") causes the agent to drop or distort its commitments, exactly the cases Cohen and Levesque's framework treats as given inputs. The meltdown loops look like an inability to *wait* calmly under uncertainty, which matters for an agent whose correct action is often "wait".

## Relevance to Elio
- Supports the view in [[03 - Experiments/Agency/Experiment - Self-Initiated Activity|Experiment - Self-Initiated Activity]] that long-run evaluation must track *why* an agent acts or stops (the belief that triggered it), not just whether it acted.
- Bears on [[Memory Architecture]]: having memory tools did not prevent derailment; what failed was keeping beliefs about pending commitments accurate (interpretation).
- A ready template for an Elio long-horizon test: a simple world, an explicit `wait` action, persistent objectives, and failure logs (proposal).

## Useful quotations or passages
- "descending into tangential 'meltdown' loops from which they rarely recover" (Abstract; quotation marks normalised).
- "mistakenly believing its orders have arrived before they actually have" (§3.2.2).

## Related
- [[Measuring AI Ability to Complete Long Tasks - Kwa et al. 2025]]
- [[Intention Is Choice with Commitment - Cohen and Levesque 1990]]
- [[Literature Synthesis - Self-Initiated Activity and Intention Persistence]]
