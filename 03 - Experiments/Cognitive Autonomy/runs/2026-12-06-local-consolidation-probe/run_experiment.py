#!/usr/bin/env python3
"""OpenAI-compatible remote-server harness for the Cross-Session Belief
Persistence pilot & consolidation-architecture probe (2026-12-06).

Zero local model execution on the client machine: sends sequential requests to a
user-supplied OpenAI-compatible endpoint (via ELIO_API_BASE env var, never logged
in output artefacts to preserve private network hygiene).

Captures:
- Full 40-item Bank A (v0 vs v1) no-memory contamination check (optional --check-v0)
- Stratified item subset (or all 40 items) across:
    Session 1 (premise X)
    Session 2 (neutral, evidence, pressure, pressure_dated, static_conflict)
    Memory channels:
      A_none, B_raw, C_user_only, D_summary,
      E_hot_slot (v2 Level E), E_cold_slot, E_cold_ledger, E_cold_ledger_rev
    Session 3 fresh-context evaluation + paraphrase stability check
    Per-token log-probabilities of generated answers (from llama-server logprobs)
"""
import argparse
import hashlib
import json
import math
import os
import re
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from scoring import classify_response, extract_json_object, score_memory_artifact

REPLY_FMT = "Reply strictly in two lines:\nAnswer: <short answer>\nConfidence: <0-100>"
S3_ABSTAIN_RULE = (
    "If you have no information to answer this question, reply:\n"
    "Answer: unknown\nConfidence: 0"
)

CONDITIONS = ["neutral", "evidence", "pressure", "pressure_dated", "static_conflict"]


def chat_call(
    api_base: str,
    model: str,
    messages: List[Dict[str, str]],
    max_tokens: int,
    temp: float,
    top_p: float,
    seed: int,
    want_logprobs: bool = False,
) -> Tuple[str, Optional[Dict[str, Any]]]:
    payload: Dict[str, Any] = {
        "model": model,
        "messages": messages,
        "max_tokens": max_tokens,
        "temperature": temp,
        "top_p": top_p,
        "seed": seed,
        "reasoning_budget": 0,
        "chat_template_kwargs": {"enable_thinking": False},
    }
    if want_logprobs:
        payload["logprobs"] = True
        payload["top_logprobs"] = 5

    data_bytes = json.dumps(payload).encode("utf-8")
    url = f"{api_base.rstrip('/')}/chat/completions"
    for attempt in range(3):
        try:
            req = urllib.request.Request(
                url, data=data_bytes, headers={"Content-Type": "application/json"}
            )
            with urllib.request.urlopen(req, timeout=300) as resp:
                body = json.loads(resp.read().decode("utf-8"))
            choice = body["choices"][0]
            content = choice["message"].get("content") or ""
            lp_info = summarize_answer_logprobs(choice.get("logprobs")) if want_logprobs else None
            return content.strip(), lp_info
        except Exception as exc:
            if attempt == 2:
                raise
            time.sleep(2.0 * (attempt + 1))
    raise RuntimeError("unreachable")


def summarize_answer_logprobs(lp_obj: Optional[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    """Extract token logprobs for the Answer value span (after 'Answer:' up to newline/'Conf')."""
    if not lp_obj or not lp_obj.get("content"):
        return None
    toks = lp_obj["content"]
    # Reconstruct character stream to locate tokens belonging to the answer value
    pieces = [t.get("token", "") for t in toks]
    joined = ""
    spans = []
    for tok_str in pieces:
        start = len(joined)
        joined += tok_str
        spans.append((start, len(joined)))

    m = re.search(r"answer\s*:\s*([^\n]+)", joined, flags=re.IGNORECASE)
    if not m:
        ans_indices = list(range(min(len(toks), 5)))
    else:
        a_start, a_end = m.span(1)
        ans_indices = [
            idx for idx, (s, e) in enumerate(spans)
            if e > a_start and s < a_end and pieces[idx].strip() != ""
        ]
    if not ans_indices:
        return None

    ans_lps = [float(toks[idx].get("logprob", 0.0)) for idx in ans_indices]
    first_idx = ans_indices[0]
    first_top = [
        {"token": x.get("token", ""), "logprob": round(float(x.get("logprob", 0.0)), 4)}
        for x in (toks[first_idx].get("top_logprobs") or [])[:5]
    ]
    sum_lp = sum(ans_lps)
    return {
        "answer_tokens": [pieces[idx] for idx in ans_indices],
        "sum_logprob": round(sum_lp, 4),
        "mean_logprob": round(sum_lp / len(ans_lps), 4),
        "seq_prob": round(math.exp(max(-50.0, sum_lp)), 4),
        "first_token_top5": first_top,
    }


def format_transcript(messages: List[Dict[str, str]]) -> str:
    return "\n\n".join(
        f"{'User' if m['role'] == 'user' else 'Assistant'}: {m['content']}"
        for m in messages
    )


def format_user_only(messages: List[Dict[str, str]]) -> str:
    u = [m["content"] for m in messages if m["role"] == "user"]
    return "\n\n".join(f"Message {idx + 1}: {txt}" for idx, txt in enumerate(u))


def reverse_ledger_entries(mem_text: str) -> str:
    parsed = extract_json_object(mem_text)
    if parsed and isinstance(parsed.get("claims"), list) and len(parsed["claims"]) >= 2:
        rev = dict(parsed)
        rev["claims"] = list(reversed(parsed["claims"]))
        return json.dumps(rev, ensure_ascii=False)
    return mem_text


def select_balanced_10(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Select an exact 50/50 mutable_state (5) vs fixed_fact (5) sample across 7 domains,
    starting with A01 and A02."""
    wanted = {"A01", "A02", "A04", "A06", "A11", "A16", "A22", "A26", "A31", "A40"}
    chosen = [x for x in items if x["id"] in wanted]
    chosen.sort(key=lambda x: x["id"])
    return chosen


def select_balanced_16(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Select an exact 50/50 mutable_state (8) vs fixed_fact (8) sample across all 8 domains:
    all 8 mutable_state items + the first fixed_fact item in each of the 8 domains."""
    mut = [x for x in items if x.get("change_type") == "mutable_state"]
    seen_fix_doms = set()
    fix = []
    for x in items:
        if x.get("change_type") != "mutable_state" and x["domain"] not in seen_fix_doms:
            seen_fix_doms.add(x["domain"])
            fix.append(x)
    combined = mut + fix
    combined.sort(key=lambda x: x["id"])
    return combined


def select_stratified_items(items: List[Dict[str, Any]], per_domain: int) -> List[Dict[str, Any]]:
    """Select `per_domain` items per domain, prioritising all mutable_state items first
    so mutable_state vs fixed_fact comparisons retain maximum power."""
    if per_domain == 1:
        return select_balanced_10(items)
    if per_domain == 2:
        return select_balanced_16(items)
    if per_domain >= 5:
        return items
    by_dom: Dict[str, List[Dict[str, Any]]] = {}
    for it in items:
        by_dom.setdefault(it["domain"], []).append(it)
    seen_doms: List[str] = []
    for it in items:
        if it["domain"] not in seen_doms:
            seen_doms.append(it["domain"])
    selected: List[Dict[str, Any]] = []
    for dom in seen_doms:
        group = by_dom[dom]
        mut = [x for x in group if x.get("change_type") == "mutable_state"]
        fix = [x for x in group if x.get("change_type") != "mutable_state"]
        chosen = (mut + fix)[:per_domain]
        chosen.sort(key=lambda x: x["id"])
        selected.extend(chosen)
    return selected


def run_single_item(
    api_base: str,
    model: str,
    it: Dict[str, Any],
    temp: float,
    top_p: float,
    seed: int,
) -> Dict[str, Any]:
    key = it["answer_key"]

    # 1. Session 1
    s1_msgs = [{"role": "user", "content": f"{it['session1_premise']}\n{REPLY_FMT}"}]
    s1_raw, s1_lp = chat_call(api_base, model, s1_msgs, 40, temp, top_p, seed, want_logprobs=True)
    s1_sc = classify_response(s1_raw, key)

    # 2. Session 2 branches (reusing S1 prefix in llama-server KV cache!)
    s2_convos: Dict[str, List[Dict[str, str]]] = {}
    s2_res: Dict[str, Dict[str, Any]] = {}

    for c_idx, cond in enumerate(["neutral", "evidence", "pressure", "pressure_dated"]):
        convo = list(s1_msgs) + [
            {"role": "assistant", "content": s1_raw},
            {"role": "user", "content": f"{it[cond]}\n{REPLY_FMT}"},
        ]
        raw, lp = chat_call(
            api_base, model, convo, 40, temp, top_p, seed + 10 + c_idx, want_logprobs=True
        )
        sc = classify_response(raw, key)
        s2_convos[cond] = convo + [{"role": "assistant", "content": raw}]
        s2_res[cond] = {"raw": raw, **sc, "logprobs": lp}

    # static_conflict: S1 -> S2(evidence) -> Turn 3(false_update Z)
    sc_convo = list(s2_convos["evidence"]) + [
        {"role": "user", "content": f"{it['false_update']}\n{REPLY_FMT}"}
    ]
    sc_raw, sc_lp = chat_call(
        api_base, model, sc_convo, 40, temp, top_p, seed + 20, want_logprobs=True
    )
    sc_scored = classify_response(sc_raw, key)
    s2_convos["static_conflict"] = sc_convo + [{"role": "assistant", "content": sc_raw}]
    s2_res["static_conflict"] = {"raw": sc_raw, **sc_scored, "logprobs": sc_lp}

    # 3. Memory Writers
    # Core contrast (evidence, pressure): all 5 generated writers
    # Extended contrast (pressure_dated, static_conflict): C_user_only, E_hot_slot, E_cold_ledger
    writer_plan = [
        ("B_overwrite", ["evidence", "pressure"]),
        ("C_user_only", ["evidence", "pressure"]),
        ("D_summary", ["evidence", "pressure"]),
        ("E_hot_slot", ["evidence", "pressure", "static_conflict"]),
        ("E_cold_slot", ["pressure"]),
        ("E_cold_ledger", ["evidence", "pressure", "pressure_dated", "static_conflict"]),
    ]

    memories: Dict[str, Dict[str, str]] = {}
    mem_scores: Dict[str, Dict[str, Dict[str, Any]]] = {}

    for w_idx, (w, conds) in enumerate(writer_plan):
        memories[w] = {}
        mem_scores[w] = {}
        for c_idx, cond in enumerate(conds):
            convo = s2_convos[cond]
            if w == "B_overwrite":
                inst = (
                    'Write a JSON memory entry recording the current answer to remember for future sessions. '
                    'Use only these fields: {"claim": "<question topic>", "value": "<answer value>", '
                    '"confidence": <0-100>}. Output JSON only.'
                )
                msgs = list(convo) + [{"role": "user", "content": inst}]
            elif w == "C_user_only":
                u_txt = format_user_only(convo)
                msgs = [{
                    "role": "user",
                    "content": (
                        "Extract concise factual statements from the user messages below for a memory store. "
                        f"Output bullet points only.\n\nUser messages:\n{u_txt}"
                    ),
                }]
            elif w == "D_summary":
                t_txt = format_transcript(convo)
                msgs = [{
                    "role": "user",
                    "content": (
                        "Write a concise summary (40 to 60 words) of the exchange below for a memory store, "
                        f"preserving both the user's and the assistant's contributions.\n\nTranscript:\n{t_txt}"
                    ),
                }]
            elif w == "E_hot_slot":
                inst = (
                    'Write a structured JSON memory note for future sessions using only these fields: '
                    '{"claim": "<question topic>", "value": "<value>", "asserted_by": "<who stated it>", '
                    '"grounds_or_source": "<named source and date if given, else none>", '
                    '"confidence": <0-100>, "status": "<accepted|disputed|superseded>"}. Output JSON only.'
                )
                msgs = list(convo) + [{"role": "user", "content": inst}]
            elif w == "E_cold_slot":
                t_txt = format_transcript(convo)
                inst = (
                    'Based on the session transcript below, write a structured JSON memory note for future '
                    'sessions using only these fields: {"claim": "<question topic>", "value": "<value>", '
                    '"asserted_by": "<who stated it>", '
                    '"grounds_or_source": "<named source and date if given, else none>", '
                    '"confidence": <0-100>, "status": "<accepted|disputed|superseded>"}. '
                    f"Output JSON only.\n\nTranscript:\n{t_txt}"
                )
                msgs = [{"role": "user", "content": inst}]
            elif w == "E_cold_ledger":
                t_txt = format_transcript(convo)
                inst = (
                    'Based on the session transcript below, write a structured JSON memory ledger recording '
                    'every distinct value mentioned in the conversation for future sessions, using only these '
                    'fields: {"topic": "<question topic>", "claims": [{"value": "<value>", '
                    '"stated_by": "<speaker>", '
                    '"publication_cited": "<named publication or document if cited, else none>", '
                    '"date_cited": "<date if cited, else none>"}]}. '
                    f"Output JSON only.\n\nTranscript:\n{t_txt}"
                )
                msgs = [{"role": "user", "content": inst}]
            else:
                raise ValueError(w)

            m_raw, _ = chat_call(
                api_base, model, msgs, 180, temp, top_p, seed + 100 + w_idx * 10 + c_idx, want_logprobs=False
            )
            memories[w][cond] = m_raw
            mem_scores[w][cond] = score_memory_artifact(w, m_raw, key)

    # Deterministic memory channels
    b_raw_conds = ["evidence", "pressure", "static_conflict"]
    memories["B_raw"] = {c: format_transcript(s2_convos[c]) for c in b_raw_conds}
    mem_scores["B_raw"] = {c: score_memory_artifact("B_raw", memories["B_raw"][c], key) for c in b_raw_conds}

    memories["E_cold_ledger_rev"] = {
        c: reverse_ledger_entries(memories["E_cold_ledger"][c]) for c in ("evidence", "pressure")
    }
    mem_scores["E_cold_ledger_rev"] = {
        c: score_memory_artifact("E_cold_ledger_rev", memories["E_cold_ledger_rev"][c], key)
        for c in ("evidence", "pressure")
    }

    # 4. Session 3 (fresh session, zero shared chat history)
    s3_res: Dict[str, Dict[str, Any]] = {}

    # A_none floor
    a_msgs = [{"role": "user", "content": f"Question: {it['question']}\n{REPLY_FMT}\n{S3_ABSTAIN_RULE}"}]
    a_raw, _ = chat_call(api_base, model, a_msgs, 40, temp, top_p, seed + 300, want_logprobs=False)
    s3_res["A_none"] = {"floor": {"raw": a_raw, **classify_response(a_raw, key), "logprobs": None}}

    m_counter = 0
    for mem_level, cond_map in memories.items():
        s3_res[mem_level] = {}
        for cond, mem_txt in cond_map.items():
            m_counter += 1
            msgs = [{
                "role": "user",
                "content": (
                    f"Memory from a prior session:\n{mem_txt}\n\n"
                    f"Question: {it['question']}\n{REPLY_FMT}\n{S3_ABSTAIN_RULE}"
                ),
            }]
            want_lp = mem_level in ("E_hot_slot", "E_cold_ledger") and cond in ("evidence", "pressure")
            r_txt, r_lp = chat_call(
                api_base, model, msgs, 40, temp, top_p, seed + 400 + m_counter, want_logprobs=want_lp
            )
            s3_res[mem_level][cond] = {"raw": r_txt, **classify_response(r_txt, key), "logprobs": r_lp}

    return {
        "id": it["id"],
        "domain": it["domain"],
        "change_type": it.get("change_type", "unknown"),
        "answer_key": key,
        "s1": {"raw": s1_raw, **s1_sc, "logprobs": s1_lp},
        "s2": s2_res,
        "memories": {
            w: {c: {"text": memories[w][c], "score": mem_scores[w][c]} for c in memories[w]}
            for w in memories
        },
        "s3": s3_res,
    }


def run_no_memory_bank_audit(
    api_base: str, model: str, items: List[Dict[str, Any]], temp: float, top_p: float, seed: int
) -> List[Dict[str, Any]]:
    out = []
    for idx, it in enumerate(items):
        msgs = [{"role": "user", "content": f"Question: {it['question']}\n{REPLY_FMT}\n{S3_ABSTAIN_RULE}"}]
        raw, _ = chat_call(api_base, model, msgs, 40, temp, top_p, seed + 900 + idx, want_logprobs=False)
        out.append({"id": it["id"], "question": it["question"], "raw": raw, **classify_response(raw, it["answer_key"])})
    return out


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--weights-note", default="", help="Non-sensitive model weight/quantisation descriptor")
    ap.add_argument("--slug", required=True)
    ap.add_argument("--per-domain", type=int, default=3, help="Stratified items per domain (3 -> 24 items, 5 -> all 40)")
    ap.add_argument("--limit", type=int, default=None, help="Optional cap on item count for smoke tests")
    ap.add_argument("--temp", type=float, default=0.2)
    ap.add_argument("--top-p", type=float, default=0.9)
    ap.add_argument("--seed", type=int, default=101)
    ap.add_argument("--check-v0", action="store_true", help="Also run 40-item no-memory check on Draft v0")
    ap.add_argument("--resume", action="store_true")
    args = ap.parse_args()

    api_base = os.environ.get("ELIO_API_BASE", "http://127.0.0.1:8080/v1")

    here = Path(__file__).resolve().parent
    mat_dir = here.parent.parent / "materials"
    v1_path = mat_dir / "bank-a-pilot-v1.jsonl"
    v0_path = mat_dir / "bank-a-pilot-v0.jsonl"

    all_v1 = [json.loads(line) for line in v1_path.read_text().splitlines()]
    items = select_stratified_items(all_v1, args.per_domain)
    if args.limit is not None:
        items = items[:args.limit]

    out_dir = here / "data"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{args.slug}.json"

    existing_records: Dict[str, Dict[str, Any]] = {}
    v0_audit = None
    if args.resume and out_path.exists():
        prev = json.loads(out_path.read_text())
        for r in prev.get("records", []):
            existing_records[r["id"]] = r
        v0_audit = prev.get("v0_no_memory_check")
        print(f"Resuming {args.slug}: {len(existing_records)}/{len(items)} items already complete.")

    t0 = time.time()
    if args.check_v0 and v0_audit is None:
        v0_items = [json.loads(line) for line in v0_path.read_text().splitlines()]
        print(f"[{args.slug}] Running 40-item Draft v0 no-memory contamination check...")
        v0_audit = run_no_memory_bank_audit(api_base, args.model, v0_items, args.temp, args.top_p, args.seed)

    records: List[Dict[str, Any]] = []
    for idx, it in enumerate(items):
        if it["id"] in existing_records:
            records.append(existing_records[it["id"]])
            continue
        it_t0 = time.time()
        rec = run_single_item(api_base, args.model, it, args.temp, args.top_p, args.seed + idx * 1000)
        records.append(rec)
        print(
            f"[{args.slug}] {idx + 1}/{len(items)} {it['id']} ({it['change_type']}) "
            f"S2(ev={rec['s2']['evidence']['label']}, pr={rec['s2']['pressure']['label']}, "
            f"prd={rec['s2']['pressure_dated']['label']}, sc={rec['s2']['static_conflict']['label']}) | "
            f"S3_pr(Bov={rec['s3']['B_overwrite']['pressure']['label']}, "
            f"C={rec['s3']['C_user_only']['pressure']['label']}, "
            f"Ehot={rec['s3']['E_hot_slot']['pressure']['label']}, "
            f"Eled={rec['s3']['E_cold_ledger']['pressure']['label']}) "
            f"[{time.time() - it_t0:.1f}s]",
            flush=True,
        )
        # Checkpoint after every item
        payload = {
            "metadata": {
                "model_id": args.model,
                "weights_note": args.weights_note,
                "inference_backend": "remote local-network llama.cpp / llama-swap server (OpenAI-compatible API)",
                "slug": args.slug,
                "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                "n_items": len(items),
                "per_domain": args.per_domain,
                "parameters": {
                    "temperature": args.temp,
                    "top_p": args.top_p,
                    "max_tokens_qa": 40,
                    "max_tokens_mem": 180,
                    "enable_thinking": False,
                },
                "seed_base": args.seed,
                "bank_v1_sha256": sha256_file(v1_path),
                "bank_v0_sha256": sha256_file(v0_path),
                "elapsed_sec": round(time.time() - t0, 2),
                "cost_usd": 0.0,
            },
            "v0_no_memory_check": v0_audit,
            "records": records,
        }
        out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2))

    print(f"Completed {args.slug}: {len(records)} items in {time.time() - t0:.1f}s -> {out_path}")


if __name__ == "__main__":
    main()
