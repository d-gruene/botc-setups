"""Kandidatensuche: liefert legale, zum Profil passende Rollen-Beutel als Startpunkt.

Die Suche ersetzt NICHT das Urteil des Setup-Designers (Agent/Mensch). Sie stellt nur sicher,
dass jede Vorlage regelkonform ist, ins Schwierigkeitsprofil fällt und sich von bereits
gewählten Varianten unterscheidet.
"""
from __future__ import annotations

import random

from .balance import metrics, random_setup
from .data import load_config, load_script
from .model import Setup
from .rules import check_lints, check_rules, profile, variant_distance


def suggest_bluffs(script, s: Setup, rng: random.Random) -> list[str]:
    taken = set(s.in_play) | ({s.drunk_as} if s.drunk_as else set())
    tf = [r for r in script.by_team("townsfolk") if r.id not in taken]
    os_ = [r for r in script.by_team("outsider") if r.id not in taken and "not_bluffable" not in r.tags]
    # glaubwürdige Bluffs: Rollen, die nachts aufwachen oder unauffällig sind
    tf.sort(key=lambda r: (not (r.wakes_first or r.wakes_other), rng.random()))
    picks = [r.id for r in tf[:2]]
    pool = [r.id for r in tf[2:4]] + ([rng.choice(os_).id] if os_ and len(s.outsiders) > 0 else [])
    rng.shuffle(pool)
    picks += pool[:1] if pool else [tf[2].id]
    return picks


def candidates(script_id: str, players: int, difficulty: str, existing: list[Setup] | None = None,
               k: int = 5, samples: int = 6000, seed: int = 1, avoid: set[str] | None = None,
               require: set[str] | None = None, allow_warnings: bool = False) -> list[dict]:
    script = load_script(script_id)
    prof = profile(difficulty)
    cfg = load_config()
    existing = existing or []
    rng = random.Random(seed * 1000 + players)
    lo, hi = prof["complexity_pct"]
    pool: list[tuple[float, Setup, dict, list]] = []
    seen = set()
    for _ in range(samples):
        s = random_setup(script, players, rng)
        s.difficulty = difficulty
        key = tuple(sorted(s.in_play))
        if key in seen:
            continue
        seen.add(key)
        if avoid and set(s.in_play) & avoid:
            continue
        if require and not require <= set(s.in_play):
            continue
        if any(i.level == "error" for i in check_rules_light(script, s)):
            continue
        lints = check_lints(script, s)
        if any(l.level == "error" for l in lints):
            continue
        m = metrics(script, s)
        zlo, zhi = prof["balance_z"]
        if not (zlo <= m["balance_z"] <= zhi) or not (lo <= m["complexity_pct"] <= hi):
            continue
        if any(variant_distance(s, e) < cfg["min_variant_distance"] for e in existing):
            continue
        warn = [l for l in lints if l.level == "warning"]
        if warn and not allow_warnings:
            continue
        centre = (lo + hi) / 2
        used = {r for e in existing for r in e.in_play}
        overlap = len(set(s.in_play) & used) / len(s.in_play)
        score = (abs(m["balance_z"] - (zlo + zhi) / 2) + 0.01 * abs(m["complexity_pct"] - centre) + 2.0 * len(warn)
                 + 0.5 * overlap + 0.05 * rng.random())
        pool.append((score, s, m, lints))
    pool.sort(key=lambda t: t[0])
    chosen: list[dict] = []
    for score, s, m, lints in pool:
        if any(variant_distance(s, c["setup"]) < 0.5 for c in chosen):
            continue
        s.bluffs = {"recommended": suggest_bluffs(script, s, rng) if players >= 7 else []}
        chosen.append({"setup": s, "metrics": m, "lints": lints, "score": round(score, 3)})
        if len(chosen) >= k:
            break
    return chosen


def check_rules_light(script, s: Setup):
    """Regelprüfung ohne Pflichtfelder (für nackte Kandidaten)."""
    s.id, s.title, s.rationale = "x", "x", "x"
    s.storyteller_notes = {"first_night": ["x"], "watch_out": ["x"], "tips": ["x"]}
    s.bluffs = {"recommended": [], "notes": "x"}
    issues = [i for i in check_rules(script, s) if i.code not in ("E-BLUFFS", "E-TRAVELLERS")]
    s.id = s.title = s.rationale = ""
    s.storyteller_notes, s.bluffs = {}, {}
    return issues
