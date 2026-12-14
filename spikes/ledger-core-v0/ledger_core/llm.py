"""Stateless model adapter. Nothing about Elio is stored in the model.

A Model is any callable taking chat messages and returning text. The
OpenAI-compatible client reads its endpoint from ELIO_API_BASE and never
logs it. No credentials are read or stored here; if an endpoint needs a key,
put it in ELIO_API_KEY in the environment. ELIO_EXTRA_BODY, if set, is a JSON
object merged into every request body (for example, to switch off a hosted
model's reasoning or pin a provider); it is opt-in and empty by default.
"""
from __future__ import annotations

import json
import os
import time
import urllib.request
from typing import Callable, Dict, List, Optional

Messages = List[Dict[str, str]]
Model = Callable[[Messages], str]


def extra_body() -> Dict:
    """Parse ELIO_EXTRA_BODY (a JSON object) or return {}."""
    raw = os.environ.get("ELIO_EXTRA_BODY", "").strip()
    if not raw:
        return {}
    val = json.loads(raw)
    if not isinstance(val, dict):
        raise ValueError("ELIO_EXTRA_BODY must be a JSON object")
    return val


class OpenAICompatible:
    def __init__(
        self,
        model: str,
        api_base: Optional[str] = None,
        max_tokens: int = 400,
        temperature: float = 0.0,
        seed: int = 0,
        timeout: int = 300,
    ):
        self.model = model
        self.api_base = (api_base or os.environ.get("ELIO_API_BASE", "http://127.0.0.1:8080/v1")).rstrip("/")
        self.max_tokens = max_tokens
        self.temperature = temperature
        self.seed = seed
        self.timeout = timeout
        # (provider, served model) as reported by the endpoint, counted per call.
        self.served: Dict[str, int] = {}

    def __call__(self, messages: Messages) -> str:
        payload = {
            "model": self.model,
            "messages": messages,
            "max_tokens": self.max_tokens,
            "temperature": self.temperature,
            "seed": self.seed,
        }
        payload.update(extra_body())
        headers = {"Content-Type": "application/json"}
        key = os.environ.get("ELIO_API_KEY")
        if key:
            headers["Authorization"] = f"Bearer {key}"
        req = urllib.request.Request(
            f"{self.api_base}/chat/completions", data=json.dumps(payload).encode("utf-8"), headers=headers
        )
        for attempt in range(3):
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    body = json.loads(resp.read().decode("utf-8"))
                tag = f"{body.get('provider') or '?'} | {body.get('model') or '?'}"
                self.served[tag] = self.served.get(tag, 0) + 1
                return (body["choices"][0]["message"].get("content") or "").strip()
            except Exception:
                if attempt == 2:
                    raise
                time.sleep(2.0 * (attempt + 1))
        raise RuntimeError("unreachable")


class ScriptedModel:
    """Test double: returns canned replies in order and records the prompts."""

    def __init__(self, replies: List[str]):
        self.replies = list(replies)
        self.prompts: List[Messages] = []

    def __call__(self, messages: Messages) -> str:
        self.prompts.append(messages)
        if not self.replies:
            raise RuntimeError("ScriptedModel ran out of replies")
        return self.replies.pop(0)
