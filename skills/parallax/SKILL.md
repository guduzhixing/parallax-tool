---
name: parallax
description: Install and run Parallax, the deep daily briefing podcast generator. Use when the user wants a daily frontier-tech briefing, podcast script, or narrated summary from arXiv/RSS sources.
---

# Parallax

Generate a deep daily briefing episode: collect yesterday's sources,
plan one main question + three deep dives (basics → mechanism → frontier),
write the spoken script, verify numerals against the source pack, review
with a second model, render a static page.

## Setup

1. Zero-install demo first (needs [uv](https://docs.astral.sh/uv/)):
   `uvx --from git+https://github.com/guduzhixing/parallax-tool.git parallax run --mock`
   For real episodes install it:
   `pip install git+https://github.com/guduzhixing/parallax-tool.git`
   (or clone and `pip install -e .`; zero runtime dependencies, Python 3.10+)
2. `parallax init` — writes `parallax.json`
3. Ask the user which OpenAI-compatible endpoint/model to use and have them
   export the key themselves (e.g. `OPENAI_API_KEY`). Never ask for the key
   value in chat; never write it into files.
4. `parallax doctor` to confirm, `parallax run --mock` for an offline demo,
   `parallax run` for a real episode.

## Notes

- Set `llm.review_model` to a different model than `llm.model` — independent
  review is a core feature, not a nicety.
- Output lands in `output/<date>/`: source_pack.md, plan.json, script.md,
  review.md, index.html.
- If deterministic gates fail, fix the script's numerals to match the source
  pack; do not bypass the gate.
