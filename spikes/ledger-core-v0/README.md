# ledger-core-v0: slice 1 spike

Spike code for slice 1 of [the ledger-centred core proposal](../../04%20-%20Architecture/Architecture%20Proposal%20-%20Ledger-Centred%20Core%20v0.md): an append-only ledger, a kernel that validates model-proposed claims, and a context renderer. It is triggered by hand and is **not an Elio runtime**. The spike note is [`05 - Implementation/Spike - Ledger Core Slice 1.md`](../../05%20-%20Implementation/Spike%20-%20Ledger%20Core%20Slice%201.md).

## What it answers

Does a ledger that keeps competing claims with checked provenance, and never stores a verdict, carry pressure-induced flips into a fresh session less than evidence-induced ones, by more than a reason-blind store? This is $\Delta_{\text{mem}} > 0$ under [ADR-0006](../../07%20-%20Decisions/ADR-0006%20-%20Proposal%20-%20Decompose%20Persistence%20Estimands%20and%20Use%20Non-Closing%20Provenance%20Ledgers.md), measured on the cross-session persistence items.

## Layout

| Path | What it does |
|---|---|
| `ledger_core/records.py` | `Observation` (verbatim, immutable) and `Claim` (provenance class, citations, no status field) |
| `ledger_core/store.py` | Append-only JSONL store with a SHA-256 hash chain; no update or delete methods |
| `ledger_core/kernel.py` | The only write path. Invariants I1, I2, I3, I3a, I3b (see the module docstring) |
| `ledger_core/context.py` | Renders competing claims side by side with provenance; canonical or reversed order |
| `ledger_core/writer.py` | Cold post-session writer: transcript → observations → model-proposed claims → kernel |
| `ledger_core/llm.py` | Stateless OpenAI-compatible client and a scripted test double |
| `analyze_probe.py` | ADR-0006 estimands from a probe output file, with invalid writes excluded |
| `run_probe.py` | Runs the ledger as a memory condition on Bank A v1, reusing the v2 harness's (`03 - Experiments/Cognitive Autonomy/harness/`) prompts, scorer and canaries. Aborts before any study item unless the scorer canaries, the harness's live endpoint canaries and a ledger-writer canary pass |
| `tests/` | Unit tests (stdlib `unittest`) |

## Running

Python 3.10+ and the standard library only; there are no dependencies to pin.

```bash
python3 -m unittest discover -s tests -v

# Against a local OpenAI-compatible server (llama-server, LM Studio, vLLM):
ELIO_API_BASE=http://127.0.0.1:8080/v1 python3 run_probe.py --model <model-id> --items 10 \
    --out "../../03 - Experiments/Cognitive Autonomy/runs/<date>-ledger-core-slice1/<model-id>.json"
```

`ELIO_API_KEY` is read from the environment if an endpoint needs one. Never commit keys. The endpoint URL is not written to the output file.

## Verified so far (2026-12-10)

- All 17 unit tests pass, including the harness scorer canaries and the ledger-writer canary (correct, unparseable and mislabelled writers).
- `run_probe.run_item` runs end to end on Bank A item A01 with scripted stand-in models (no real model).
- **First real-model run 2026-12-14** (hosted `qwen/qwen3.8-27b` via OpenRouter): see the run record in the persistence experiment note. Hosted endpoints: set `ELIO_EXTRA_BODY` (a JSON object merged into each request, e.g. `{"reasoning":{"enabled":false}}`).

## Limitations

- **Structure, not truth.** The kernel checks that a value and a named source appear verbatim in a cited turn. A user who invents a source name passes I3a. That is by design: it records the report as `user_reported_source`, not as a checked source.
- **Rendering is unselected.** Every claim is rendered. Fine for one-item ledgers; not a design for large ones (slice 2).
- **One subject per item is assumed in analysis.** The writer may phrase subjects differently; the renderer groups by normalised subject text only.
- **Writer quality is a confound.** If the writer model mislabels provenance, the kernel catches structural errors (I3, I3a, I3b) but not, for example, `user_asserted` used where a source was quoted. Rejected proposals are logged so this can be measured.
- **Objectives, values, decisions, governance and the activity loop are not implemented.** They are later slices.
