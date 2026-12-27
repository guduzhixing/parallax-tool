"""Pipeline: collect -> plan -> write (3-layer deep dives) -> verify ->
independent review -> TTS (optional) -> static site.

Mock mode runs the whole skeleton offline with bundled example sources,
so anyone can see the output shape before spending a cent on APIs.
"""
from __future__ import annotations
import html, json
from datetime import date, timedelta
from pathlib import Path

from . import llm, verify
from .config import api_key

MOCK_SOURCES = [
    {"title": "Example: a robot learns from imagined rollouts",
     "url": "https://example.org/robot-imagination", "tier": "A",
     "summary": "A model-based policy improves success rate from 41% to 63% "
                "on 12 manipulation tasks by planning in latent space."},
    {"title": "Example: audit coverage hides whole failure classes",
     "url": "https://example.org/audit-coverage", "tier": "B",
     "summary": "Overall recall of 92% coexisted with 0% recall on one "
                "violation class across 861 simulated attacks."},
    {"title": "Example: open weights, closed racks",
     "url": "https://example.org/open-weights", "tier": "C",
     "summary": "The team says its 560B model is MIT-licensed; serving it "
                "needs 8 large-memory GPUs, per the project page."},
]

PROMPT_PLAN = """You are the editor of a daily frontier-tech briefing podcast.
From the source pack below, pick ONE main question for today and THREE
deep-dive topics. Each deep dive must support three layers: basics
(definition + first principles), mechanism (how it works, key numbers),
and frontier (limits, counter-arguments). Topics that only support one
layer go to the map, not the deep dives. Output JSON:
{{"main_question": "...", "deep_dives": ["...", "...", "..."],
  "map": ["...", "..."]}}
Source pack:
{pack}"""

PROMPT_WRITE = """Write a spoken briefing script (about 30 minutes) in
{language}. Structure: hook with a concrete person facing a decision ->
today's map (5-6 items, grouped) -> three deep dives, each basics ->
mechanism -> frontier, ending on tension not summary -> cross-links ->
open questions. Rules: every numeral must come from the source pack;
vendor self-descriptions keep hedge words ("the team says"); never
invent sources. Plan: {plan}
Source pack:
{pack}"""

PROMPT_REVIEW = """You are an independent reviewer. Check the script
against the source pack: numerals traceable, hedge words preserved,
no invented claims, structure complete. Reply PASS or list issues.
Script:
{script}
Source pack:
{pack}"""

def _pack_text(sources: list[dict]) -> str:
    return "\n\n".join(f"[{s['tier']}] {s['title']}\n{s['url']}\n{s['summary']}"
                       for s in sources)

def _mock_script(sources: list[dict], day: str) -> str:
    lines = [f"# Parallax mock episode — {day}", "",
             "Main question: what should you believe when the headline "
             "number and the mechanism disagree?", ""]
    for i, s in enumerate(sources, 1):
        lines += [f"## Deep dive {i}: {s['title']}", "",
                  f"Basics. {s['summary']}", "",
                  "Mechanism. (mock) The numbers above are the load-bearing "
                  "ones; everything else is commentary.", "",
                  "Frontier. (mock) What would falsify this? A replication "
                  "that keeps the denominator and changes the conclusion.", ""]
    return "\n".join(lines)

def run(cfg: dict, mock: bool = False, day: str | None = None) -> Path:
    if day:
        try:
            date.fromisoformat(day)
        except ValueError:
            raise SystemExit(f"invalid --date {day!r}: use YYYY-MM-DD") from None
    day = day or (date.today() - timedelta(days=1)).isoformat()
    if not mock and not api_key(cfg):
        raise SystemExit(f"missing API key: set ${cfg['llm']['api_key_env']} "
                         "(or try the offline demo: parallax run --mock)")
    out = Path(cfg["output_dir"]) / day
    out.mkdir(parents=True, exist_ok=True)
    if not mock:
        llm.check_key(cfg["llm"]["base_url"], api_key(cfg))
    print("collecting sources..." if not mock else "mock mode: bundled example sources")
    sources = MOCK_SOURCES if mock else _collect(cfg, day)
    if not sources:
        raise SystemExit("no sources collected — check network and "
                         "sources.arxiv_categories in parallax.json, then retry")
    pack = _pack_text(sources)
    (out / "source_pack.md").write_text(pack, encoding="utf-8")

    if mock:
        plan = {"main_question": "mock", "deep_dives": [s["title"] for s in sources],
                "map": []}
        script = _mock_script(sources, day)
        review = "PASS (mock — no model called)"
    else:
        key = api_key(cfg)
        base, model = cfg["llm"]["base_url"], cfg["llm"]["model"]
        plan_raw = llm.chat(base, key, model, PROMPT_PLAN.format(pack=pack))
        plan = json.loads(plan_raw[plan_raw.find("{"):plan_raw.rfind("}") + 1])
        script = llm.chat(base, key, model, PROMPT_WRITE.format(
            language=cfg["language"], plan=json.dumps(plan, ensure_ascii=False),
            pack=pack), max_tokens=16000)
        review_model = cfg["llm"].get("review_model") or model
        review = llm.chat(base, key, review_model,
                          PROMPT_REVIEW.format(script=script, pack=pack))

    (out / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2),
                                   encoding="utf-8")
    (out / "script.md").write_text(script, encoding="utf-8")
    issues = verify.verify(script, pack)
    (out / "review.md").write_text(
        f"Deterministic gates: {'PASS' if not issues else issues}\n\n{review}",
        encoding="utf-8")
    _render_site(out, day, script)
    print(f"episode written to {out} (verify: {'PASS' if not issues else issues})")
    print(f"open {out / 'index.html'} in a browser, or read {out / 'script.md'}")
    return out

def _collect(cfg: dict, day: str) -> list[dict]:
    # Minimal collector: arXiv RSS per category. Production Parallax uses a
    # wider pool (journals, official blogs, GitHub) — extend here.
    import urllib.request, xml.etree.ElementTree as ET
    items = []
    for cat in cfg["sources"]["arxiv_categories"]:
        url = f"https://rss.arxiv.org/rss/{cat}"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "parallax-tool/0.1"})
            root = ET.fromstring(urllib.request.urlopen(req, timeout=30).read())
        except Exception as e:
            print(f"warn: {url}: {e}")
            continue
        for it in root.iter("item"):
            items.append({"title": it.findtext("title", "").strip(),
                          "url": it.findtext("link", "").strip(), "tier": "A",
                          "summary": (it.findtext("description", "") or "")[:600]})
            if len(items) >= 40:
                return items
    return items

def _render_site(out: Path, day: str, script: str) -> None:
    body = html.escape(script).replace("\n", "<br>\n")
    (out / "index.html").write_text(
        f'<!DOCTYPE html><html><head><meta charset="utf-8">'
        f"<title>Parallax {day}</title></head><body>{body}</body></html>",
        encoding="utf-8")
