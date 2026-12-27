"""parallax init / run / doctor"""
from __future__ import annotations
import argparse, json, os, sys
from pathlib import Path

from . import __version__
from .config import DEFAULTS, api_key, load_config
from .pipeline import run

def cmd_init(_args) -> int:
    p = Path("parallax.json")
    if p.exists():
        print("parallax.json already exists — not overwriting")
        return 1
    p.write_text(json.dumps(DEFAULTS, ensure_ascii=False, indent=2), encoding="utf-8")
    print("wrote parallax.json — set your API key env var, then: parallax run")
    print("no key yet? try the offline demo: parallax run --mock")
    return 0

def cmd_doctor(args) -> int:
    cfg = load_config(args.config)
    print(f"parallax-tool {__version__}  python {sys.version.split()[0]}")
    print(f"config: {'parallax.json found' if Path('parallax.json').exists() else 'defaults (run parallax init)'}")
    print(f"llm: {cfg['llm']['base_url']} model={cfg['llm']['model']} "
          f"review={cfg['llm'].get('review_model') or '(same)'}")
    print(f"api key ${cfg['llm']['api_key_env']}: "
          f"{'set' if api_key(cfg) else 'NOT set (mock mode still works)'}")
    print(f"tts engine: {cfg['tts']['engine']}")
    print(f"output dir: {cfg['output_dir']}")
    return 0

def cmd_run(args) -> int:
    cfg = load_config(args.config)
    run(cfg, mock=args.mock, day=args.date)
    return 0

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="parallax",
        description="Deep daily briefing podcast generator")
    ap.add_argument("--version", action="version", version=__version__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init", help="write parallax.json")
    d = sub.add_parser("doctor", help="check config and environment")
    d.add_argument("--config")
    r = sub.add_parser("run", help="produce one episode")
    r.add_argument("--config")
    r.add_argument("--mock", action="store_true",
                   help="offline demo with bundled example sources, no API calls")
    r.add_argument("--date", help="material date YYYY-MM-DD (default: yesterday)")
    args = ap.parse_args(argv)
    return {"init": cmd_init, "doctor": cmd_doctor, "run": cmd_run}[args.cmd](args)

if __name__ == "__main__":
    raise SystemExit(main())
