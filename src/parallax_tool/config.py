"""Config loading. Secrets come from environment variables only."""
from __future__ import annotations
import json, os
from pathlib import Path

DEFAULTS = {
    "language": "zh",
    "timezone_offset_hours": 8,
    "llm": {"base_url": "https://api.openai.com/v1", "model": "gpt-4o-mini",
            "review_model": "", "api_key_env": "OPENAI_API_KEY"},
    "tts": {"engine": "none", "voice": "zh-CN-XiaoxiaoNeural", "speed": 105},
    "sources": {"arxiv_categories": ["cs.AI", "cs.LG", "cs.CL", "cs.RO"],
                "rss": ["https://deepmind.google/blog/rss.xml",
                        "https://openai.com/news/rss.xml"]},
    "output_dir": "output",
}

class ConfigError(RuntimeError):
    pass

def load_config(path: str | None = None) -> dict:
    cfg = json.loads(json.dumps(DEFAULTS))
    p = Path(path) if path else Path("parallax.json")
    if path and not p.exists():
        raise ConfigError(f"config file not found: {path}")
    if p.exists():
        try:
            user = json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            raise ConfigError(f"{p} is not valid JSON: {e}. "
                              "Fix it or delete it and re-run: parallax init") from None
        if not isinstance(user, dict):
            raise ConfigError(f"{p} must contain a JSON object")
        for k, v in user.items():
            if isinstance(v, dict) and isinstance(cfg.get(k), dict):
                cfg[k].update(v)
            else:
                cfg[k] = v
    return cfg

def api_key(cfg: dict) -> str | None:
    return os.environ.get(cfg["llm"].get("api_key_env", "OPENAI_API_KEY"))
