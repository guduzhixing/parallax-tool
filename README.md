# 🌌 Parallax

**Yesterday's frontier tech, explained like it matters — a deep, reviewed,
narrated daily briefing you generate yourself.**

[简体中文](README.zh-CN.md) · Live example: https://yunyu-x.github.io/parallax/

<!-- Screenshot placeholder: add docs/screenshot-site.png (episode page) and
     docs/screenshot-terminal.png (parallax run --mock output) before launch. -->

Most AI news tools are radars: they collect, score, and summarize. Parallax
is the opposite bet — fewer topics, explained properly. Every episode picks
**one main question** and **three deep dives**, each built in three layers:
basics (definition + first principles) → mechanism (how it works, key
numbers) → frontier (limits, counter-arguments, what would falsify it).
A second model reviews the script against the source pack, and deterministic
gates block any numeral that can't be traced to a source.

## Quick start (3 steps)

```bash
pip install parallax-tool        # or: pip install -e . from a clone
parallax init                    # writes parallax.json
parallax run --mock              # offline demo, no API key needed
```

For a real episode, set any OpenAI-compatible endpoint and key:

```bash
export OPENAI_API_KEY=...        # or DeepSeek / MiniMax / local vLLM, see parallax.json
parallax doctor
parallax run                     # yesterday's sources -> output/<date>/
```

To run it on a schedule with GitHub Actions, copy
`examples/daily.yml.disabled` to `.github/workflows/daily.yml` in your repo
and set the `OPENAI_API_KEY` secret.

Or let your coding agent set it up:

```bash
npx skills add <owner>/parallax --skill parallax -g
```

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

## Status

MVP extracted from a production pipeline that has published daily since
2025-11 (see the live example). Collector and TTS are intentionally minimal
in this release; the editorial method — plan, three layers, gates, review —
is the product. Issues and PRs welcome.

## License

MIT
