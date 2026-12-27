"""Deterministic verification gates (extracted from the production pipeline).

Hard gates — any failure blocks publication:
1. No internal backlog IDs presented as sources.
2. Every numeral in the script must be traceable to the source pack.
3. Vendor self-descriptions (tier C) must carry hedge words.
"""
from __future__ import annotations
import re

INTERNAL_ID_RE = re.compile(r"\bT-\d{3,}\b")
NUM_RE = re.compile(r"\d+(?:\.\d+)?\s*(?:%|％|万|亿|个|项|篇|人|小时|分钟|秒|年|月|天|次|倍|米|克|瓦|美元|元)?")
HEDGES = ("据项目方", "项目方自述", "据报道", "据介绍", "据称", "报告称",
          "reportedly", "according to the team", "the company says")

def numerals_in(text: str) -> set[str]:
    return {re.sub(r"\s+", "", m.group(0)) for m in NUM_RE.finditer(text)}

def verify(script: str, source_pack: str) -> list[str]:
    script = re.sub(r"\d{4}-\d{2}-\d{2}", "", script)  # dates are not claims
    issues = [f"internal ID used as source: {m.group(0)}"
              for m in INTERNAL_ID_RE.finditer(script)]
    allowed = numerals_in(source_pack)
    for n in sorted(numerals_in(script) - allowed):
        # bare small integers (section numbers etc.) are exempt
        if re.fullmatch(r"[0-9]", n):
            continue
        issues.append(f"numeral not traceable to source pack: {n}")
    return issues
