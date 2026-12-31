# 🌌 Parallax

**Yesterday's frontier tech, explained like it matters — a deep, reviewed,
narrated daily briefing you generate yourself.**

[![Stars](https://img.shields.io/github/stars/guduzhixing/parallax-tool?style=social)](https://github.com/guduzhixing/parallax-tool/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](pyproject.toml)
[![Latest release](https://img.shields.io/github/v/release/guduzhixing/parallax-tool?label=Release)](https://github.com/guduzhixing/parallax-tool/releases/latest)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

[简体中文](README.zh-CN.md) · 🎧 [Live example — real daily episodes](https://yunyu-x.github.io/parallax/)

![Offline mock demo](docs/terminal-demo.svg)

![Numeral gate blocks an untraceable figure](docs/gate-demo.svg)

Most AI news tools are radars: they collect, score, and summarize. Parallax
is the opposite bet — fewer topics, explained properly. Every episode picks
**one main question** and **three deep dives**, each built in three layers:
basics (definition + first principles) → mechanism (how it works, key
numbers) → frontier (limits, counter-arguments, what would falsify it).
A second model reviews the script against the source pack, and deterministic
gates block any numeral that can't be traced to a source.

**30-second tour:** yesterday's sources → 1 main question + 3 deep dives →
second-model review + numeral gates → spoken script, audio, static site.

## Quick start (no API key)

Zero-install, if you have [uv](https://docs.astral.sh/uv/) — one line,
nothing lands in your Python environment (zero runtime dependencies):

```bash
uvx --from git+https://github.com/guduzhixing/parallax-tool.git parallax run --mock
```

Or install it (2 steps):

```bash
pip install git+https://github.com/guduzhixing/parallax-tool.git
parallax run --mock              # offline demo episode, no config or key needed
```

That writes a sample episode to `output/<date>/` — open its `index.html`
or read `script.md`.

> Python 3.10+. If `pip install` says "externally-managed-environment"
> (Ubuntu/Debian/Homebrew), use a venv or pipx instead:
> `pipx install git+https://github.com/guduzhixing/parallax-tool.git`
> Windows (PowerShell): use `py -m pip install ...` and set the key with
> `$env:OPENAI_API_KEY="..."`.


For a real episode, set any OpenAI-compatible endpoint and key:

```bash
parallax init                    # writes parallax.json
export OPENAI_API_KEY=...        # or DeepSeek / MiniMax / local vLLM, see parallax.json
parallax doctor
parallax run                     # yesterday's sources -> output/<date>/
```

To run it on a schedule with GitHub Actions, copy
`examples/daily.yml.disabled` to `.github/workflows/daily.yml` in your repo
and set the `OPENAI_API_KEY` secret.

Or let your coding agent set it up:

```bash
npx skills add guduzhixing/parallax-tool --skill parallax -g
```

## What you get

Each run writes one self-contained episode folder you can read, listen to,
or publish as-is:

```text
output/<date>/
├── source_pack.md   # the collected sources every number must trace back to
├── plan.json        # 1 main question + 3 deep dives
├── script.md        # spoken script (basics → mechanism → frontier)
├── review.md        # second-model review against the source pack
└── index.html       # static episode page, GitHub Pages-ready
```

No episode is published when the numeral gates fail — fix the figure to
match `source_pack.md` and re-run. A real, daily-published example lives
at [yunyu-x.github.io/parallax](https://yunyu-x.github.io/parallax/).

## How it works

```mermaid
flowchart LR
    A[Collect<br/>arXiv · RSS · blogs] --> B[Editor plan<br/>1 question + 3 deep dives]
    B --> C[Write<br/>basics → mechanism → frontier]
    C --> D[Deterministic gates<br/>numerals traceable · hedges kept]
    D --> E[Independent review<br/>second model]
    E --> F[TTS audio<br/>optional]
    E --> G[Static site<br/>GitHub Pages-ready]
```

## Parallax vs. news-radar tools

| | News radars (e.g. Horizon) | Parallax |
|---|---|---|
| Unit | Many items, scored & summarized | 1 question + 3 deep dives |
| Depth | Headline + context | Basics → mechanism → frontier |
| Trust | Source links | Numeral traceability gates + second-model review |
| Output | Text briefing | Spoken script + audio + static site |
| Best for | "What happened?" | "What should I believe, and why?" |

Use a radar to scan. Use Parallax to understand.

## Configuration

`parallax.json` (see `examples/config.example.json`): LLM base URL / model /
review model (use a *different* model for review — that's the point), TTS
engine, source categories, language, output dir. Keys come from environment
variables only; nothing secret lives in the repo.

## FAQ

**Do I need an API key?** Not to try it — `parallax run --mock` runs the
full skeleton offline with no key. A real episode needs any
OpenAI-compatible endpoint (OpenAI / DeepSeek / MiniMax / local vLLM).

**What does it cost?** Parallax is MIT and free. You pay only your model
provider: one episode is a handful of LLM calls (plan, write, review), so
cost depends on the model you pick — a cheap model for writing plus a
different one for review is the intended setup.

**Does it support Chinese?** Yes — the production pipeline publishes in
Chinese daily (see the live example), and this README has a
[简体中文版](README.zh-CN.md). Set `language` in `parallax.json`.

**How is this different from Horizon / news radars?** Radars scan many
items and summarize; Parallax explains few topics properly — one question,
three layered deep dives, second-model review, and gates that block
untraceable numerals. Use a radar to scan, Parallax to understand.

**Can I run it on a schedule?** Yes — copy `examples/daily.yml.disabled`
to `.github/workflows/daily.yml` in your repo and set the
`OPENAI_API_KEY` secret, or run `parallax run` from cron.

## Development

No runtime dependencies; tests use only the standard library:

```bash
python -m unittest discover -s tests -v   # numeral gates + offline mock smoke test
```

## Roadmap

- [ ] PyPI package (`pip install parallax-tool`)
- [ ] Richer collectors (more source types, dedup across days)
- [ ] Better TTS voices and two-host dialogue mode
- [ ] Anchor tracking: revisit past claims when new evidence lands
- [ ] More languages and topic packs

## Status

MVP extracted from a production pipeline publishing daily episodes
since November 2026 (see the live example). Collector and TTS are intentionally minimal
in this release; the editorial method — plan, three layers, gates, review —
is the product. Issues and PRs welcome.

## ⭐ Star it if this is your kind of briefing

If you want fewer topics explained properly — with every numeral traceable
to a source — a star helps other builders find Parallax, and tells us to
keep hardening the collector and TTS. Issues and PRs welcome.

## License

MIT
