# Changelog

All notable changes to Parallax are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/); versions follow SemVer.

## [Unreleased]

### Added
- README "What you get" episode-folder tour (English + 简体中文, the latter
  also gains the how-it-works diagram); agent skill now leads with the
  zero-install `uvx` demo; `examples/config.example.json` pretty-printed
- Zero-install try-out via `uvx --from git+https://github.com/guduzhixing/parallax-tool.git parallax run --mock` (verified end to end; zero runtime dependencies)
- Test suite (`tests/`, standard library only): numeral-traceability gates
  including the 250亿→2500亿 inflation case, plus an offline mock smoke test
- PyPI-ready project metadata: classifiers and Repository/Issues/Changelog URLs

## [0.1.0] - 2026-12-27

First public release, extracted from a production pipeline publishing daily
episodes since November 2026.

### Added
- CLI: `parallax init` / `parallax doctor` / `parallax run [--mock]`
- Editorial pipeline: collect (arXiv · RSS) → editor plan (1 main question +
  3 deep dives) → three-layer writing (basics → mechanism → frontier)
- Deterministic numeral-traceability gates: figures not found in the source
  pack block publication; hedge words ("reportedly", "self-reported") are kept
- Independent second-model review against the source pack
- Offline `--mock` demo: full skeleton run with no API key
- Optional edge-tts audio and a GitHub Pages-ready static site output
- Agent skill form: `npx skills add guduzhixing/parallax-tool --skill parallax -g`
- Bilingual README (English / 简体中文), MIT license

### Notes
- Collector and TTS are intentionally minimal in this release; the editorial
  method — plan, three layers, gates, review — is the product.
- Keys come from environment variables only; nothing secret lives in the repo.
