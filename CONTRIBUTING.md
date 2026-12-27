# Contributing to Parallax

Thanks for helping make daily briefings deeper and more trustworthy.

## Quick setup

```bash
git clone https://github.com/guduzhixing/parallax-tool.git
cd parallax-tool
python3 -m venv .venv && . .venv/bin/activate
pip install -e .
parallax run --mock        # offline demo, no API key needed
```

Python 3.10+. Zero required dependencies — keep it that way if you can;
optional extras go in `pyproject.toml` under `[project.optional-dependencies]`.

## Ground rules (the editorial method is the product)

1. **Numerals must trace to sources.** Any change touching writing or
   verification must keep the deterministic gates intact — a figure that
   can't be found in the source pack blocks publication.
2. **Hedges are load-bearing.** "Reportedly", "self-reported", "not peer
   reviewed" must survive rewrites.
3. **Review stays independent.** The reviewer model should differ from the
   writer model; don't merge those roles.
4. **No secrets in the repo.** Keys come from environment variables only.
5. **Mock must stay offline and keyless.** `parallax run --mock` is the
   30-second first impression; it must never need network or an API key.

## Pull requests

- One change per PR; describe what and why, and how you tested it
  (mock run output is great evidence).
- Match the existing style: small modules, plain functions, explicit UTF-8,
  `pathlib` paths, no emoji in CLI output.
- Update README (both languages if user-facing) and CHANGELOG when behavior
  changes.

## Issues

Use the bug / feature templates. For bugs, include your Python version,
the exact command, and the full error output. For source/feed requests,
include a sample URL.

## License

Contributions are accepted under the MIT license.
