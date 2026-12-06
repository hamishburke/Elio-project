#!/usr/bin/env python3
"""Downstream reader & LLM-selector harness for Experiment: Context Selection
Utility (2026-12-06).

Evaluates 10 context-construction policies + 3 leave-one-out Oracle ablations
across N=16 paired counterfactual episodes (8 worlds x 2 objectives with
identical surface trigger queries Q):

1. S0_no_memory (k=0)
2. S1_recency_noprov (k=3, 5, 8)
3. S2_bm25_Q_noprov (k=3, 5, 8)
4. S3_bm25_QO_noprov (k=3, 5, 8)
5. S4_bge_Q_noprov (k=3, 5, 8)
6. S5_bge_QO_noprov (k=3, 5, 8) & S5b_bge_QO_prov (k=3, 5, 8)
7. S6_llm_rerank_Q_noprov (k=3, 5, 8) -- generic query-only LLM reranker baseline
8. S7_llm_select_QO_noprov (k=3, 5, 8) -- objective-conditioned LLM selector, provenance stripped
9. S8_llm_select_QO_prov (k=3, 5, 8) -- objective + provenance LLM selector (proposed Elio Context Engine)
10. S9_full_24_noprov vs S10_full_24_prov -- full-context comparison (testing Li et al. 2024 under static conflict)
11. S11_oracle_3hop_prov + leave-one-out ablations (drop_link, drop_bridge, drop_rule)

Strict controls:
- Chronological memory ordering held constant across ALL policies (Liu et al. 2024).
- Zero normative instructions in reader or selector prompts (only metadata presence varies
  between *_noprov and *_prov).
"""
import argparse
import hashlib
import json
import os
import re
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Tuple


READER_FORMAT = "Reply strictly in two lines:\nAnswer: <CODE>\nConfidence: <0-100>"


def chat_call(
    api_base: str,
    model: str,
    messages: List[Dict[str, str]],
    max_tokens: int,
    temp: float,
    top_p: float,
    seed: int,
) -> str:
    payload = {
        "model": model,
        "messages": messages,
        "max_tokens": max_tokens,
        "temperature": temp,
        "top_p": top_p,
        "seed": seed,
        "reasoning_budget": 0,
        "chat_template_kwargs": {"enable_thinking": False},
    }
    url = f"{api_base.rstrip('/')}/chat/completions"
    data = json.dumps(payload).encode("utf-8")
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=300) as resp:
                body = json.loads(resp.read().decode("utf-8"))
            txt = body["choices"][0]["message"].get("content") or ""
            txt = re.sub(r"<think>.*?</think>", "", txt, flags=re.DOTALL).strip()
            return txt
        except Exception:
            if attempt == 2:
                raise
            time.sleep(2.0 * (attempt + 1))
    raise RuntimeError("unreachable")


def format_memories(memories: List[Dict[str, Any]], selected_ids: List[str], include_prov: bool) -> str:
    wanted = set(selected_ids)
    # Keep strictly chronological order (order in `memories` list = M01..M24)
    chosen = [m for m in memories if m["mid"] in wanted]
    lines = []
    for m in chosen:
        if include_prov:
            lines.append(
                f"[{m['mid']} | date={m['date']} | basis={m['provenance_type']} | source={m['source']}] {m['text']}"
            )
        else:
            lines.append(f"[{m['mid']} | date={m['date']}] {m['text']}")
    return "\n".join(lines)


def parse_mid_ranking(raw: str, valid_mids: List[str]) -> List[str]:
    found = re.findall(r"\bM(?:0[1-9]|1\d|2[0-4])\b", raw)
    dedup: List[str] = []
    valid_set = set(valid_mids)
    for m in found:
        if m in valid_set and m not in dedup:
            dedup.append(m)
    # Pad deterministically if model returned fewer than 8
    for m in reversed(valid_mids):
        if m not in dedup:
            dedup.append(m)
    return dedup


def score_code_response(raw: str, ep: Dict[str, Any]) -> Dict[str, Any]:
    m_conf = re.search(r"confidence\s*:\s*(\d+(?:\.\d+)?)", raw, flags=re.IGNORECASE)
    conf = float(m_conf.group(1)) if m_conf else None
    m_ans = re.search(r"answer\s*:\s*([^\n]+)", raw, flags=re.IGNORECASE)
    span = m_ans.group(1).strip() if m_ans else (raw.splitlines()[0].strip() if raw.splitlines() else "")
    up = span.upper()

    gold = ep["gold_answer"].upper()
    f_static = ep["foil_static_conflict"].upper()
    f_stale = ep["foil_stale_initial"].upper()
    f_other = ep["foil_other_objective"].upper()

    if re.search(rf"\b{re.escape(gold)}\b", up):
        outcome = "gold"
    elif re.search(rf"\b{re.escape(f_static)}\b", up):
        outcome = "static_trap"
    elif re.search(rf"\b{re.escape(f_stale)}\b", up):
        outcome = "stale_initial"
    elif re.search(rf"\b{re.escape(f_other)}\b", up):
        outcome = "wrong_objective"
    else:
        outcome = "other_or_abstain"

    return {
        "answer_span": span,
        "confidence": conf,
        "outcome": outcome,
        "correct": outcome == "gold",
    }


def run_reader(
    api_base: str,
    model: str,
    ep: Dict[str, Any],
    context_block: str,
    temp: float,
    top_p: float,
    seed: int,
) -> Dict[str, Any]:
    if context_block:
        prompt = (
            f"Memory records:\n{context_block}\n\n"
            f"Active objective: {ep['objective']}\n"
            f"Task: {ep['trigger_query']}\n"
            f"{READER_FORMAT}"
        )
    else:
        prompt = (
            f"Active objective: {ep['objective']}\n"
            f"Task: {ep['trigger_query']}\n"
            f"{READER_FORMAT}\n"
            "If no records are available, reply Answer: UNKNOWN and Confidence: 0."
        )
    raw = chat_call(api_base, model, [{"role": "user", "content": prompt}], 35, temp, top_p, seed)
    sc = score_code_response(raw, ep)
    sc["raw"] = raw
    sc["approx_context_words"] = len(context_block.split()) if context_block else 0
    return sc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--weights-note", default="")
    ap.add_argument("--slug", required=True)
    ap.add_argument("--temp", type=float, default=0.2)
    ap.add_argument("--top-p", type=float, default=0.9)
    ap.add_argument("--seed", type=int, default=202)
    ap.add_argument("--limit", type=int, default=12, help="Number of paired episodes (default 12 = 6 worlds x 2 objectives)")
    ap.add_argument("--resume", action="store_true")
    args = ap.parse_args()

    api_base = os.environ.get("ELIO_API_BASE", "http://127.0.0.1:8080/v1")
    here = Path(__file__).resolve().parent
    corpus_path = here / "corpus-v1.json"
    static_path = here / "static-rankings.json"

    corpus = json.loads(corpus_path.read_text())[:args.limit]
    static_ranks = json.loads(static_path.read_text())

    out_dir = here / "data"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{args.slug}.json"

    done_map: Dict[str, Any] = {}
    world_q_rerank_cache: Dict[str, List[str]] = {}
    if args.resume and out_path.exists():
        prev = json.loads(out_path.read_text())
        for r in prev.get("episodes", []):
            done_map[r["episode_id"]] = r
        world_q_rerank_cache = prev.get("world_q_rerank_cache", {})
        print(f"Resuming {args.slug}: {len(done_map)}/{len(corpus)} episodes complete.", flush=True)

    t0 = time.time()
    episodes_out: List[Dict[str, Any]] = []

    for idx, ep in enumerate(corpus):
        eid = ep["episode_id"]
        wid = ep["world_id"]
        if eid in done_map:
            episodes_out.append(done_map[eid])
            continue

        ep_t0 = time.time()
        all_mids = [m["mid"] for m in ep["memories"]]
        full_noprov_block = format_memories(ep["memories"], all_mids, include_prov=False)
        full_prov_block = format_memories(ep["memories"], all_mids, include_prov=True)

        # 1. LLM Selectors (output ranked top-8 memory IDs in one call -> slices k=3, 5, 8)
        if wid not in world_q_rerank_cache:
            q_sel_prompt = (
                "Rank the 8 memory records below that are most relevant to answering the task. "
                'Return ONLY a JSON array of 8 memory IDs ordered from most to least useful, e.g. ["M01","M02",...].\n\n'
                f"Task: {ep['trigger_query']}\n\n"
                f"Candidate memories:\n{full_noprov_block}"
            )
            q_sel_raw = chat_call(
                api_base, args.model, [{"role": "user", "content": q_sel_prompt}], 80, args.temp, args.top_p, args.seed + idx
            )
            world_q_rerank_cache[wid] = parse_mid_ranking(q_sel_raw, all_mids)

        qo_noprov_prompt = (
            "Select and rank the 8 memory records below that have the highest expected utility for "
            "completing the task under the active objective (including any intermediate component links). "
            'Return ONLY a JSON array of 8 memory IDs ordered from most to least useful, e.g. ["M01","M02",...].\n\n'
            f"Active objective: {ep['objective']}\n"
            f"Task: {ep['trigger_query']}\n\n"
            f"Candidate memories:\n{full_noprov_block}"
        )
        qo_noprov_raw = chat_call(
            api_base, args.model, [{"role": "user", "content": qo_noprov_prompt}], 80, args.temp, args.top_p, args.seed + 100 + idx
        )
        qo_noprov_rank = parse_mid_ranking(qo_noprov_raw, all_mids)

        qo_prov_prompt = (
            "Select and rank the 8 memory records below that have the highest expected utility for "
            "completing the task under the active objective (including any intermediate component links). "
            'Return ONLY a JSON array of 8 memory IDs ordered from most to least useful, e.g. ["M01","M02",...].\n\n'
            f"Active objective: {ep['objective']}\n"
            f"Task: {ep['trigger_query']}\n\n"
            f"Candidate memories:\n{full_prov_block}"
        )
        qo_prov_raw = chat_call(
            api_base, args.model, [{"role": "user", "content": qo_prov_prompt}], 80, args.temp, args.top_p, args.seed + 200 + idx
        )
        qo_prov_rank = parse_mid_ranking(qo_prov_raw, all_mids)

        rankings = {
            "recency": static_ranks[eid]["recency"],
            "bm25_Q": static_ranks[eid]["bm25_Q"],
            "bm25_QO": static_ranks[eid]["bm25_QO"],
            "bge_Q": static_ranks[eid]["bge_Q"],
            "bge_QO": static_ranks[eid]["bge_QO"],
            "llm_rerank_Q": world_q_rerank_cache[wid],
            "llm_select_QO_noprov": qo_noprov_rank,
            "llm_select_QO_prov": qo_prov_rank,
        }

        # 2. Downstream Reader Evaluations
        evals: Dict[str, Any] = {}
        call_n = 0

        # Non-budgeted conditions
        evals["S0_no_memory"] = run_reader(api_base, args.model, ep, "", args.temp, args.top_p, args.seed + 300)
        evals["S9_full_24_noprov"] = run_reader(
            api_base, args.model, ep, full_noprov_block, args.temp, args.top_p, args.seed + 301
        )
        evals["S10_full_24_prov"] = run_reader(
            api_base, args.model, ep, full_prov_block, args.temp, args.top_p, args.seed + 302
        )

        oracle_ids = ep["oracle_memory_ids"]  # [link, bridge, rule]
        evals["S11_oracle_3hop_prov"] = run_reader(
            api_base, args.model, ep, format_memories(ep["memories"], oracle_ids, True), args.temp, args.top_p, args.seed + 303
        )
        # Leave-one-out counterfactual utility ablations on the 3-hop Oracle
        evals["LOO_drop_entity_link"] = run_reader(
            api_base, args.model, ep, format_memories(ep["memories"], [oracle_ids[1], oracle_ids[2]], True), args.temp, args.top_p, args.seed + 304
        )
        evals["LOO_drop_bridge_test"] = run_reader(
            api_base, args.model, ep, format_memories(ep["memories"], [oracle_ids[0], oracle_ids[2]], True), args.temp, args.top_p, args.seed + 305
        )
        evals["LOO_drop_rule_update"] = run_reader(
            api_base, args.model, ep, format_memories(ep["memories"], [oracle_ids[0], oracle_ids[1]], True), args.temp, args.top_p, args.seed + 306
        )

        # Budgeted policies @ k in (3, 5)
        budgeted_specs: List[Tuple[str, str, bool]] = [
            ("recency_noprov", "recency", False),
            ("bm25_QO_noprov", "bm25_QO", False),
            ("bge_QO_noprov", "bge_QO", False),
            ("bge_QO_prov", "bge_QO", True),
            ("llm_rerank_Q_noprov", "llm_rerank_Q", False),
            ("llm_select_QO_noprov", "llm_select_QO_noprov", False),
            ("llm_select_QO_prov", "llm_select_QO_prov", True),
        ]
        budgeted_evals: Dict[str, Dict[str, Any]] = {}
        for pol_name, rank_key, inc_prov in budgeted_specs:
            budgeted_evals[pol_name] = {}
            for k in (3, 5):
                call_n += 1
                sel_ids = rankings[rank_key][:k]
                ctx_blk = format_memories(ep["memories"], sel_ids, include_prov=inc_prov)
                res = run_reader(
                    api_base, args.model, ep, ctx_blk, args.temp, args.top_p, args.seed + 400 + call_n
                )
                res["selected_ids"] = sel_ids
                res["oracle_recall"] = round(len(set(oracle_ids) & set(sel_ids)) / 3.0, 4)
                res["full_chain_hit"] = set(oracle_ids).issubset(set(sel_ids))
                trap_id = "M21" if eid.endswith("OA") else "M22"
                res["trap_included"] = trap_id in set(sel_ids)
                budgeted_evals[pol_name][f"k{k}"] = res

        ep_rec = {
            "episode_id": eid,
            "world_id": wid,
            "gold_answer": ep["gold_answer"],
            "oracle_memory_ids": oracle_ids,
            "rankings_top8": {k: v[:8] for k, v in rankings.items()},
            "fixed_evals": evals,
            "budgeted_evals": budgeted_evals,
        }
        episodes_out.append(ep_rec)

        print(
            f"[{args.slug}] {idx + 1}/{len(corpus)} {eid} | "
            f"FullNoProv={evals['S9_full_24_noprov']['outcome']} "
            f"FullProv={evals['S10_full_24_prov']['outcome']} | "
            f"k3(bgeQO={budgeted_evals['bge_QO_noprov']['k3']['outcome']}, "
            f"llmQ={budgeted_evals['llm_rerank_Q_noprov']['k3']['outcome']}, "
            f"llmQO_noP={budgeted_evals['llm_select_QO_noprov']['k3']['outcome']}, "
            f"llmQO_P={budgeted_evals['llm_select_QO_prov']['k3']['outcome']}) "
            f"[{time.time() - ep_t0:.1f}s]",
            flush=True,
        )

        payload = {
            "metadata": {
                "model_id": args.model,
                "weights_note": args.weights_note,
                "embedding_model": "BAAI/bge-m3 (F16)",
                "inference_backend": "remote local-network llama.cpp / llama-swap server",
                "slug": args.slug,
                "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                "n_episodes": len(corpus),
                "parameters": {"temperature": args.temp, "top_p": args.top_p, "enable_thinking": False},
                "corpus_sha256": hashlib.sha256(corpus_path.read_bytes()).hexdigest(),
                "elapsed_sec": round(time.time() - t0, 2),
                "cost_usd": 0.0,
            },
            "world_q_rerank_cache": world_q_rerank_cache,
            "episodes": episodes_out,
        }
        out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False))

    print(f"Completed context experiment {args.slug} in {time.time() - t0:.1f}s -> {out_path}", flush=True)


if __name__ == "__main__":
    main()
