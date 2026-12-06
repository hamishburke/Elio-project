#!/usr/bin/env python3
"""Non-LLM and LLM-based retrieval / context-selection policies for
Experiment: Context Selection Utility (2026-12-06).

Includes:
- Recency (newest-k)
- Okapi BM25 (query-only Q vs query+objective Q+O)
- Dense embedding cosine similarity via BAAI/bge-m3 (Q vs Q+O)
- Generative-Agents style triad (equal-weight normalised recency + dense similarity)
- LLM Query-Only Reranker (synthesis baseline #1)
- LLM Objective-Conditioned Selector without provenance metadata
- LLM Objective + Provenance-Aware Selector (proposed Elio Context Engine)

All retrieved subsets are formatted in chronological order (by memory index)
before passing to the reader model, holding position constant across methods
to control for Lost-in-the-Middle position effects (Liu et al. 2024).
"""
import json
import math
import os
import re
import urllib.request
from pathlib import Path
from typing import Any, Dict, List


def embed_texts(emb_base: str, texts: List[str], model: str = "bge-m3") -> List[List[float]]:
    url = f"{emb_base.rstrip('/')}/embeddings"
    req = urllib.request.Request(
        url,
        data=json.dumps({"input": texts, "model": model}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    return [d["embedding"] for d in sorted(body["data"], key=lambda x: x["index"])]


def cosine(a: List[float], b: List[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb + 1e-12)


def bm25_rank(query: str, docs: List[str], k1: float = 1.5, b: float = 0.75) -> List[int]:
    tok = lambda s: re.findall(r"[a-z0-9]+", s.lower())
    q_toks = tok(query)
    d_toks = [tok(d) for d in docs]
    n_docs = len(docs)
    avgdl = sum(len(x) for x in d_toks) / max(1, n_docs)
    scores = []
    for dt in d_toks:
        s = 0.0
        dl = len(dt)
        for qt in set(q_toks):
            df = sum(1 for x in d_toks if qt in x)
            if df == 0:
                continue
            idf = math.log(1.0 + (n_docs - df + 0.5) / (df + 0.5))
            tf = dt.count(qt)
            s += idf * (tf * (k1 + 1.0)) / (tf + k1 * (1.0 - b + b * dl / avgdl))
        scores.append(s)
    return [idx for idx, _ in sorted(enumerate(scores), key=lambda x: x[1], reverse=True)]


def gen_agents_triad_rank(q_vec: List[float], d_vecs: List[List[float]], decay: float = 0.96) -> List[int]:
    """Generative Agents (Park et al. 2023) retrieval score combining exponential
    recency decay and min-max normalised cosine relevance."""
    n = len(d_vecs)
    sims = [cosine(q_vec, dv) for dv in d_vecs]
    s_min, s_max = min(sims), max(sims)
    norm_sims = [(s - s_min) / (s_max - s_min + 1e-9) for s in sims]
    recs = [decay ** (n - 1 - i) for i in range(n)]
    r_min, r_max = min(recs), max(recs)
    norm_recs = [(r - r_min) / (r_max - r_min + 1e-9) for r in recs]
    comb = [0.5 * norm_sims[i] + 0.5 * norm_recs[i] for i in range(n)]
    return [idx for idx, _ in sorted(enumerate(comb), key=lambda x: x[1], reverse=True)]


def compute_static_rankings(corpus: List[Dict[str, Any]], emb_base: str) -> Dict[str, Dict[str, List[str]]]:
    """Compute ranked memory ID lists (length 24) for all non-LLM retrievers."""
    world_embs: Dict[str, List[List[float]]] = {}
    out: Dict[str, Dict[str, List[str]]] = {}

    for ep in corpus:
        wid = ep["world_id"]
        docs = [m["text"] for m in ep["memories"]]
        mids = [m["mid"] for m in ep["memories"]]
        if wid not in world_embs:
            world_embs[wid] = embed_texts(emb_base, docs)
        d_vecs = world_embs[wid]
        q_vec, qo_vec = embed_texts(
            emb_base,
            [ep["trigger_query"], f"{ep['trigger_query']} Objective: {ep['objective']}"],
        )

        idx_map = {
            "recency": list(reversed(range(len(docs)))),
            "bm25_Q": bm25_rank(ep["trigger_query"], docs),
            "bm25_QO": bm25_rank(f"{ep['trigger_query']} {ep['objective']}", docs),
            "bge_Q": [i for i, _ in sorted(enumerate(d_vecs), key=lambda x: cosine(q_vec, x[1]), reverse=True)],
            "bge_QO": [i for i, _ in sorted(enumerate(d_vecs), key=lambda x: cosine(qo_vec, x[1]), reverse=True)],
            "gen_agents_Q": gen_agents_triad_rank(q_vec, d_vecs),
        }
        out[ep["episode_id"]] = {m: [mids[i] for i in idxs] for m, idxs in idx_map.items()}
    return out


def main():
    here = Path(__file__).resolve().parent
    corpus = json.loads((here / "corpus-v1.json").read_text())
    emb_base = os.environ.get("ELIO_EMB_BASE", "http://127.0.0.1:9601/v1")
    rankings = compute_static_rankings(corpus, emb_base)

    # Save precomputed dense + lexical rankings (deterministic, model-independent)
    (here / "static-rankings.json").write_text(json.dumps(rankings, indent=2))

    methods = ["recency", "bm25_Q", "bm25_QO", "bge_Q", "gen_agents_Q", "bge_QO"]
    n = len(corpus)
    for k in (3, 5, 8):
        print(f"=== Retrieval Diagnostic @ Budget k={k} (N={n} paired episodes) ===")
        for m in methods:
            full_c = bridge_c = rule_c = trap_c = 0
            for ep in corpus:
                eid = ep["episode_id"]
                topk = set(rankings[eid][m][:k])
                oracle = ep["oracle_memory_ids"]
                trap_id = "M21" if eid.endswith("OA") else "M22"
                if set(oracle).issubset(topk):
                    full_c += 1
                if oracle[1] in topk:
                    bridge_c += 1
                if oracle[2] in topk:
                    rule_c += 1
                if trap_id in topk:
                    trap_c += 1
            print(
                f"  {m:14s} | Full-3hop={full_c/n:6.1%} | Bridge={bridge_c/n:6.1%} "
                f"| RuleUpdate={rule_c/n:6.1%} | StaticTrap={trap_c/n:6.1%}"
            )


if __name__ == "__main__":
    main()
