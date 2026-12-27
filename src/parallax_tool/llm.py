"""Minimal OpenAI-compatible chat client (stdlib only)."""
from __future__ import annotations
import json, urllib.request

def chat(base_url: str, api_key: str, model: str, prompt: str,
         max_tokens: int = 8000, timeout: int = 300) -> str:
    body = json.dumps({"model": model, "max_tokens": max_tokens,
                       "messages": [{"role": "user", "content": prompt}]}).encode()
    req = urllib.request.Request(base_url.rstrip("/") + "/chat/completions",
                                 data=body, method="POST")
    req.add_header("Content-Type", "application/json")
    req.add_header("Authorization", f"Bearer {api_key}")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = json.loads(r.read())
    return data["choices"][0]["message"]["content"]
