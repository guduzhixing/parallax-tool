"""Minimal OpenAI-compatible chat client (stdlib only)."""
from __future__ import annotations
import json, urllib.error, urllib.request

class LLMError(RuntimeError):
    pass

def chat(base_url: str, api_key: str, model: str, prompt: str,
         max_tokens: int = 8000, timeout: int = 300) -> str:
    body = json.dumps({"model": model, "max_tokens": max_tokens,
                       "messages": [{"role": "user", "content": prompt}]}).encode()
    req = urllib.request.Request(base_url.rstrip("/") + "/chat/completions",
                                 data=body, method="POST")
    req.add_header("Content-Type", "application/json")
    req.add_header("Authorization", f"Bearer {api_key}")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            data = json.loads(r.read())
    except urllib.error.HTTPError as e:
        hint = {401: "check your API key", 403: "key lacks access to this model",
                404: "check llm.base_url and llm.model in parallax.json",
                429: "rate limited or out of quota, retry later"}.get(e.code, "")
        raise LLMError(f"LLM request failed: HTTP {e.code} {e.reason}"
                       + (f" — {hint}" if hint else "")) from None
    except urllib.error.URLError as e:
        raise LLMError(f"cannot reach LLM at {base_url}: {e.reason} "
                       "— check network and llm.base_url") from None
    try:
        return data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError):
        raise LLMError(f"unexpected LLM response shape: {str(data)[:200]}") from None

def check_key(base_url: str, api_key: str, timeout: int = 15) -> None:
    """Fail fast on a wrong key before collecting sources. Providers
    without /models just warn via silence — only 401/403 abort."""
    req = urllib.request.Request(base_url.rstrip("/") + "/models")
    req.add_header("Authorization", f"Bearer {api_key}")
    try:
        urllib.request.urlopen(req, timeout=timeout).read()
    except urllib.error.HTTPError as e:
        if e.code in (401, 403):
            raise LLMError(f"API key rejected (HTTP {e.code}) — check your key") from None
    except urllib.error.URLError as e:
        raise LLMError(f"cannot reach LLM at {base_url}: {e.reason} "
                       "— check network and llm.base_url") from None
