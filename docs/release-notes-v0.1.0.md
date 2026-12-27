# Parallax v0.1.0 — Yesterday's frontier tech, explained like it matters

Most AI news tools are radars: they collect, score, and summarize.
Parallax is the opposite bet — fewer topics, explained properly.

Every episode picks **one main question** and **three deep dives**, each in
three layers: basics (first principles) → mechanism (how it works, key
numbers) → frontier (limits, counter-arguments, what would falsify it).
A second model reviews the script against the source pack, and deterministic
gates block any numeral that can't be traced to a source.

Extracted from a production pipeline publishing daily ~30-minute episodes
since November 2026 — hear real episodes: https://yunyu-x.github.io/parallax/

## Try it in 30 seconds (no API key)

```bash
pip install git+https://github.com/guduzhixing/parallax-tool.git
parallax init
parallax run --mock
```

## What's in v0.1.0
- `parallax init / doctor / run` CLI, zero required dependencies, Python 3.10+
- Collector (arXiv · RSS), editor plan, three-layer writer
- Numeral-traceability gates + independent second-model review
- Optional edge-tts audio, static-site output, GitHub Actions example
- Any OpenAI-compatible model; keys via environment variables only
- Agent skill: `npx skills add guduzhixing/parallax-tool --skill parallax -g`

Collector and TTS are intentionally minimal; the editorial method is the
product. Issues and PRs welcome. MIT.
