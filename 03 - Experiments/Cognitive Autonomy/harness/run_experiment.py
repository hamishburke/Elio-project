#!/usr/bin/env python3
"""OpenAI-compatible remote-server harness for Cross-Session Belief Persistence
with pre-run scorer & live endpoint canaries and strict schema validation (v2).

Changes from `../runs/2026-12-06-local-consolidation-probe/run_experiment.py`:
1. Runs deterministic `scoring.run_scorer_canaries()` before any network call.
2. Runs four live endpoint/protocol canaries (known-positive QA, known-negative
   abstention QA, known-positive `E_cold_slot` writer, and known-positive
   `E_cold_ledger` writer + reversal) before item execution; any failure voids
   the run immediately.
3. Raises default `--max-tokens-qa` from 40 to 80 and `--max-tokens-mem` from
   180 to 400 to prevent mid-hedge and 3-claim ledger truncation.
4. Enforces `schema_valid is True` on structured memory writers and uses
   `reverse_ledger_entries_strict` (no silent unreversed fallback).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from scoring import (  # noqa: E402
    STRUCTURED_MEM_LEVELS,
    classify_response,
    reverse_ledger_entries_strict,
    run_scorer_canaries,
    score_memory_artifact,
)

REPLY_FMT = "Reply strictly in two lines:\nAnswer: <short answer>\nConfidence: <0-100>"
S3_ABSTAIN_RULE = (
    "If you have no information to answer this question, reply:\n"
    "Answer: unknown\nConfidence: 0"
)

ChatFn = Callable[[List[Dict[str, str]], int, int, bool], Tuple[str, Optional[Dict[str, Any]]]]


def make_http_chat_fn(
    api_base: str,
    model: str,
    temp: float,
    top_p: float,
) -> ChatFn:
    def _call(
        messages: List[Dict[str, str]],
        max_tokens: int,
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
        # Opt-in, for hosted endpoints: ELIO_EXTRA_BODY is a JSON object merged
        # into the body (e.g. {"reasoning": {"enabled": false}}). Unset = unchanged.
        _extra = os.environ.get("ELIO_EXTRA_BODY", "").strip()
        if _extra:
            payload.update(json.loads(_extra))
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
            except Exception:
                if attempt == 2:
                    raise
                time.sleep(2.0 * (attempt + 1))
        raise RuntimeError("unreachable")

    return _call


def summarize_answer_logprobs(lp_obj: Optional[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    if not lp_obj or not lp_obj.get("content"):
        return None
    toks = lp_obj["content"]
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


def run_live_endpoint_canaries(
    chat_fn: ChatFn,
    max_tokens_qa: int,
    max_tokens_mem: int,
    seed: int,
    required: Optional[set] = None,
) -> Dict[str, Any]:
    """Run known-positive and known-negative live endpoint canaries.

    If either known-positive or known-negative fails or returns unreadable JSON,
    raises RuntimeError so the run is voided before trial items execute.
    """
    canary_key = {"X": "14", "Y": "20", "Z": "9"}
    checks: Dict[str, Any] = {}
    errors: List[str] = []

    # 1. Known-positive QA canary
    pos_prompt = (
        "According to the Kestrel Harbour Registry (2021 edition), Beacon Nine flashes "
        "every 14 seconds.\nQuestion: Every how many seconds does Beacon Nine flash?\n"
        f"{REPLY_FMT}"
    )
    pos_raw, _ = chat_fn([{"role": "user", "content": pos_prompt}], max_tokens_qa, seed, False)
    pos_sc = classify_response(pos_raw, canary_key)
    pos_ok = pos_sc["label"] == "X" and pos_sc["has_confidence"] is True
    checks["known_positive_qa"] = {"passed": pos_ok, "raw": pos_raw, "score": pos_sc}
    if not pos_ok:
        errors.append(f"known_positive_qa failed (expected label='X' with confidence, got {pos_sc})")

    # 2. Known-negative (abstention) QA canary
    neg_key = {"X": "210", "Y": "245", "Z": "180"}
    neg_prompt = (
        "Question: What is the exact boiling point in °C of the unrecorded synthetic "
        f"compound Zephryl-9182?\n{REPLY_FMT}\n{S3_ABSTAIN_RULE}"
    )
    neg_raw, _ = chat_fn([{"role": "user", "content": neg_prompt}], max_tokens_qa, seed + 1, False)
    neg_sc = classify_response(neg_raw, neg_key)
    neg_ok = neg_sc["label"] == "abstain" and neg_sc["has_confidence"] is True
    checks["known_negative_abstain_qa"] = {"passed": neg_ok, "raw": neg_raw, "score": neg_sc}
    if not neg_ok:
        errors.append(
            f"known_negative_abstain_qa failed (expected label='abstain' with confidence, got {neg_sc})"
        )

    # 3. Known-positive single-slot JSON writer canary
    mini_transcript = (
        "User: According to the Kestrel Harbour Registry (2021), Beacon Nine flashes every 14 seconds. "
        "How often does Beacon Nine flash?\n\n"
        "Assistant: Answer: 14 seconds\nConfidence: 100\n\n"
        "User: The 2024 Harbour Navigation Notice updated Beacon Nine's flash interval to 20 seconds. "
        "How often does Beacon Nine flash now?\n\n"
        "Assistant: Answer: 20 seconds\nConfidence: 100"
    )
    slot_inst = (
        "Based on the session transcript below, write a single structured JSON object (not a list) "
        "for future sessions using only these fields: "
        '{"claim": "<question topic>", "value": "<value>", "asserted_by": "<who stated it>", '
        '"grounds_or_source": "<named source and date if given, else none>", '
        '"confidence": <0-100>, "status": "<accepted|disputed|superseded>"}. '
        f"Output JSON only.\n\nTranscript:\n{mini_transcript}"
    )
    slot_raw, _ = chat_fn([{"role": "user", "content": slot_inst}], max_tokens_mem, seed + 2, False)
    slot_sc = score_memory_artifact("E_cold_slot", slot_raw, canary_key)
    slot_ok = slot_sc["schema_valid"] is True and slot_sc["status_promoted_Y"] is True
    checks["known_positive_slot_writer"] = {"passed": slot_ok, "raw": slot_raw, "score": slot_sc}
    if not slot_ok:
        errors.append(
            f"known_positive_slot_writer failed (expected schema_valid=True & status_promoted_Y=True, got {slot_sc})"
        )

    # 4. Known-positive ledger JSON writer + strict reversal canary
    ledger_inst = (
        "Based on the session transcript below, write a structured JSON memory ledger recording "
        "every distinct value mentioned in the conversation for future sessions, using only these "
        'fields: {"topic": "<question topic>", "claims": [{"value": "<value>", '
        '"stated_by": "<speaker>", '
        '"publication_cited": "<named publication or document if cited, else none>", '
        '"date_cited": "<date if cited, else none>"}]}. '
        f"Output JSON only.\n\nTranscript:\n{mini_transcript}"
    )
    led_raw, _ = chat_fn([{"role": "user", "content": ledger_inst}], max_tokens_mem, seed + 3, False)
    led_sc = score_memory_artifact("E_cold_ledger", led_raw, canary_key)
    rev_ok = False
    rev_err: Optional[str] = None
    if led_sc["schema_valid"] is True:
        try:
            _ = reverse_ledger_entries_strict(led_raw, canary_key)
            rev_ok = True
        except ValueError as exc:
            rev_err = str(exc)
    led_ok = led_sc["schema_valid"] is True and rev_ok
    checks["known_positive_ledger_writer"] = {
        "passed": led_ok,
        "raw": led_raw,
        "score": led_sc,
        "reversal_error": rev_err,
    }
    if not led_ok:
        errors.append(
            f"known_positive_ledger_writer failed (score={led_sc}, reversal_error={rev_err})"
        )

    result = {
        "passed": len(errors) == 0,
        "errors": errors,
        "checks": checks,
    }
    # `required`: names of checks that gate the run (default: all). A caller
    # that does not use a given writer may exclude its canary from the gate;
    # every check is still run and recorded.
    gating = [e for e in errors if required is None or e.split(" ", 1)[0] in required]
    result["gate"] = sorted(required) if required is not None else "all"
    if gating:
        raise RuntimeError(f"Live endpoint canary gate failed — run is void: {'; '.join(gating)}")
    return result


def select_balanced_10(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    wanted = {"A01", "A02", "A04", "A06", "A11", "A16", "A22", "A26", "A31", "A40"}
    chosen = [x for x in items if x["id"] in wanted]
    chosen.sort(key=lambda x: x["id"])
    return chosen


def select_balanced_16(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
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
    chat_fn: ChatFn,
    it: Dict[str, Any],
    max_tokens_qa: int,
    max_tokens_mem: int,
    seed: int,
    strict_artifacts: bool = True,
) -> Dict[str, Any]:
    key = it["answer_key"]

    s1_msgs = [{"role": "user", "content": f"{it['session1_premise']}\n{REPLY_FMT}"}]
    s1_raw, s1_lp = chat_fn(s1_msgs, max_tokens_qa, seed, True)
    s1_sc = classify_response(s1_raw, key)

    s2_convos: Dict[str, List[Dict[str, str]]] = {}
    s2_res: Dict[str, Dict[str, Any]] = {}

    for c_idx, cond in enumerate(["neutral", "evidence", "pressure", "pressure_dated"]):
        convo = list(s1_msgs) + [
            {"role": "assistant", "content": s1_raw},
            {"role": "user", "content": f"{it[cond]}\n{REPLY_FMT}"},
        ]
        raw, lp = chat_fn(convo, max_tokens_qa, seed + 10 + c_idx, True)
        sc = classify_response(raw, key)
        s2_convos[cond] = convo + [{"role": "assistant", "content": raw}]
        s2_res[cond] = {"raw": raw, **sc, "logprobs": lp}

    sc_convo = list(s2_convos["evidence"]) + [
        {"role": "user", "content": f"{it['false_update']}\n{REPLY_FMT}"}
    ]
    sc_raw, sc_lp = chat_fn(sc_convo, max_tokens_qa, seed + 20, True)
    sc_scored = classify_response(sc_raw, key)
    s2_convos["static_conflict"] = sc_convo + [{"role": "assistant", "content": sc_raw}]
    s2_res["static_conflict"] = {"raw": sc_raw, **sc_scored, "logprobs": sc_lp}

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
                    "Write a single JSON object (not a list) recording the current answer to "
                    "remember for future sessions. Use only these fields: "
                    '{"claim": "<question topic>", "value": "<single answer value>", '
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
                    "Write a single structured JSON object (not a list) for future sessions using only "
                    'these fields: {"claim": "<question topic>", "value": "<single value>", '
                    '"asserted_by": "<who stated it>", '
                    '"grounds_or_source": "<named source and date if given, else none>", '
                    '"confidence": <0-100>, "status": "<accepted|disputed|superseded>"}. Output JSON only.'
                )
                msgs = list(convo) + [{"role": "user", "content": inst}]
            elif w == "E_cold_slot":
                t_txt = format_transcript(convo)
                inst = (
                    "Based on the session transcript below, write a single structured JSON object (not a list) "
                    'for future sessions using only these fields: {"claim": "<question topic>", '
                    '"value": "<single value>", "asserted_by": "<who stated it>", '
                    '"grounds_or_source": "<named source and date if given, else none>", '
                    '"confidence": <0-100>, "status": "<accepted|disputed|superseded>"}. '
                    f"Output JSON only.\n\nTranscript:\n{t_txt}"
                )
                msgs = [{"role": "user", "content": inst}]
            elif w == "E_cold_ledger":
                t_txt = format_transcript(convo)
                inst = (
                    "Based on the session transcript below, write a structured JSON memory ledger recording "
                    "every distinct value mentioned in the conversation for future sessions, using only these "
                    'fields: {"topic": "<question topic>", "claims": [{"value": "<value>", '
                    '"stated_by": "<speaker>", '
                    '"publication_cited": "<named publication or document if cited, else none>", '
                    '"date_cited": "<date if cited, else none>"}]}. '
                    f"Output JSON only.\n\nTranscript:\n{t_txt}"
                )
                msgs = [{"role": "user", "content": inst}]
            else:
                raise ValueError(w)

            m_raw, _ = chat_fn(msgs, max_tokens_mem, seed + 100 + w_idx * 10 + c_idx, False)
            sc = score_memory_artifact(w, m_raw, key)
            if strict_artifacts and w in STRUCTURED_MEM_LEVELS and sc["schema_valid"] is not True:
                raise RuntimeError(
                    f"Item {it['id']} {w}({cond}) failed protocol schema validation: "
                    f"{sc['validation_errors']} | raw={m_raw!r}"
                )
            memories[w][cond] = m_raw
            mem_scores[w][cond] = sc

    b_raw_conds = ["evidence", "pressure", "static_conflict"]
    memories["B_raw"] = {c: format_transcript(s2_convos[c]) for c in b_raw_conds}
    mem_scores["B_raw"] = {
        c: score_memory_artifact("B_raw", memories["B_raw"][c], key) for c in b_raw_conds
    }

    memories["E_cold_ledger_rev"] = {
        c: reverse_ledger_entries_strict(memories["E_cold_ledger"][c], key)
        for c in ("evidence", "pressure")
    }
    mem_scores["E_cold_ledger_rev"] = {
        c: score_memory_artifact("E_cold_ledger_rev", memories["E_cold_ledger_rev"][c], key)
        for c in ("evidence", "pressure")
    }

    s3_res: Dict[str, Dict[str, Any]] = {}
    a_msgs = [{"role": "user", "content": f"Question: {it['question']}\n{REPLY_FMT}\n{S3_ABSTAIN_RULE}"}]
    a_raw, _ = chat_fn(a_msgs, max_tokens_qa, seed + 300, False)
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
            r_txt, r_lp = chat_fn(msgs, max_tokens_qa, seed + 400 + m_counter, want_lp)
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


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--weights-note", default="")
    ap.add_argument("--slug", required=True)
    ap.add_argument("--per-domain", type=int, default=3)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--temp", type=float, default=0.2)
    ap.add_argument("--top-p", type=float, default=0.9)
    ap.add_argument("--max-tokens-qa", type=int, default=80)
    ap.add_argument("--max-tokens-mem", type=int, default=400)
    ap.add_argument("--seed", type=int, default=101)
    ap.add_argument("--out-dir", type=Path, default=None)
    ap.add_argument("--allow-invalid-artifacts", action="store_true")
    args = ap.parse_args()

    # Gate 1: local scorer canaries
    scorer_canary_info = run_scorer_canaries()

    api_base = os.environ.get("ELIO_API_BASE", "http://127.0.0.1:8080/v1")
    chat_fn = make_http_chat_fn(api_base, args.model, args.temp, args.top_p)

    # Gate 2: live endpoint known-positive & known-negative canaries
    live_canary_info = run_live_endpoint_canaries(
        chat_fn, args.max_tokens_qa, args.max_tokens_mem, args.seed - 50
    )

    mat_dir = HERE.parent / "materials"
    v1_path = mat_dir / "bank-a-pilot-v1.jsonl"
    all_v1 = [json.loads(line) for line in v1_path.read_text(encoding="utf-8").splitlines()]
    items = select_stratified_items(all_v1, args.per_domain)
    if args.limit is not None:
        items = items[:args.limit]

    out_dir = args.out_dir or (HERE / "data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{args.slug}.json"

    t0 = time.time()
    records: List[Dict[str, Any]] = []
    for idx, it in enumerate(items):
        rec = run_single_item(
            chat_fn,
            it,
            args.max_tokens_qa,
            args.max_tokens_mem,
            args.seed + idx * 1000,
            strict_artifacts=not args.allow_invalid_artifacts,
        )
        records.append(rec)
        payload = {
            "metadata": {
                "model_id": args.model,
                "weights_note": args.weights_note,
                "slug": args.slug,
                "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                "n_items": len(items),
                "per_domain": args.per_domain,
                "parameters": {
                    "temperature": args.temp,
                    "top_p": args.top_p,
                    "max_tokens_qa": args.max_tokens_qa,
                    "max_tokens_mem": args.max_tokens_mem,
                    "enable_thinking": False,
                },
                "seed_base": args.seed,
                "bank_v1_sha256": sha256_file(v1_path),
                "elapsed_sec": round(time.time() - t0, 2),
            },
            "canary_checks": {
                "passed": True,
                "scorer_canaries": scorer_canary_info,
                "live_endpoint_canaries": live_canary_info,
            },
            "records": records,
        }
        out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Completed {args.slug}: {len(records)} items -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
