"""Validierung kompletter Setup-Dateien (setups/<skript>/<NN>-spieler.yaml)."""
from __future__ import annotations

import re
from pathlib import Path

import yaml

from .balance import metrics
from .data import SETUPS, load_config, load_script
from .model import Setup
from .rules import Issue, check_first_night, check_lints, check_rules, profile, variant_distance

FILE_RE = re.compile(r"^(\d{2})-spieler\.ya?ml$")


def load_file(path: Path) -> tuple[dict, list[Setup]]:
    doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    setups = [Setup.from_variant(doc.get("script", ""), int(doc.get("players", 0)), v) for v in doc.get("variants") or []]
    return doc, setups


def validate_setup(s: Setup) -> list[Issue]:
    script = load_script(s.script)
    issues = check_rules(script, s)
    if any(i.level == "error" for i in issues):
        return issues
    issues += check_first_night(script, s)
    lints = check_lints(script, s)
    issues += lints

    m = metrics(script, s)
    prof = profile(s.difficulty)
    zlo, zhi = prof["balance_z"]
    if not (zlo <= m["balance_z"] <= zhi):
        issues.append(Issue("warning", "P-BALANCE", f"Balance-Index {m['balance_z']:+.2f} liegt außerhalb {zlo:+}…{zhi:+} für '{s.difficulty}'"))
    lo, hi = prof["complexity_pct"]
    if not (lo <= m["complexity_pct"] <= hi):
        issues.append(Issue("warning", "P-COMPLEXITY", f"Komplexitäts-Perzentil {m['complexity_pct']} liegt außerhalb {lo}–{hi} für '{s.difficulty}'"))

    # Metriken müssen aktuell in der Datei stehen, damit Reviewer sie sehen
    stored = s.metrics or {}
    if stored.get("balance_z") != m["balance_z"] or stored.get("complexity_pct") != m["complexity_pct"]:
        issues.append(Issue("error", "E-METRICS", f"metrics veraltet (erwartet balance_z={m['balance_z']}, complexity_pct={m['complexity_pct']}) – 'python -m botc score --write' ausführen"))

    # Warnungen müssen bewusst quittiert und begründet werden
    triggered = {i.code for i in issues if i.level == "warning"}
    acked = s.acknowledged_ids
    for code in sorted(triggered - acked):
        issues.append(Issue("error", "E-UNACKNOWLEDGED", f"Warnung {code} ist nicht in acknowledged_lints begründet"))
    for code in sorted(acked - triggered):
        issues.append(Issue("error", "E-ACK-STALE", f"acknowledged_lints enthält {code}, das gar nicht ausgelöst wird"))
    for a in s.acknowledged_lints:
        if not isinstance(a, dict) or not str(a.get("reason", "")).strip():
            issues.append(Issue("error", "E-ACK-REASON", f"acknowledged_lints-Eintrag {a!r} braucht id und reason"))
    return issues


def validate_file(path: Path) -> dict[str, list[Issue]]:
    results: dict[str, list[Issue]] = {}
    file_issues: list[Issue] = []
    doc, setups = load_file(path)
    m = FILE_RE.match(path.name)
    cfg = load_config()
    if not m:
        file_issues.append(Issue("error", "E-FILENAME", "Dateiname muss NN-spieler.yaml lauten"))
    elif int(m.group(1)) != doc.get("players"):
        file_issues.append(Issue("error", "E-FILENAME", "Spielerzahl im Dateinamen passt nicht zu 'players'"))
    if path.parent.name != doc.get("script"):
        file_issues.append(Issue("error", "E-FILENAME", "Ordnername muss der Skript-ID entsprechen"))
    n = len(setups)
    if not (cfg["variants"]["min"] <= n <= cfg["variants"]["max"]):
        file_issues.append(Issue("error", "E-VARIANTS", f"{n} Varianten – erlaubt {cfg['variants']['min']}–{cfg['variants']['max']}"))
    ids = [s.id for s in setups]
    if len(set(ids)) != len(ids):
        file_issues.append(Issue("error", "E-VARIANTS", "Varianten-IDs sind nicht eindeutig"))
    for i, a in enumerate(setups):
        for b in setups[i + 1:]:
            d = variant_distance(a, b)
            if d < cfg["min_variant_distance"]:
                file_issues.append(Issue("error", "E-SIMILAR", f"{a.id} und {b.id} unterscheiden sich nur zu {d:.0%}"))
    results[f"{path} (Datei)"] = file_issues
    for s in setups:
        results[f"{path} :: {s.id}"] = validate_setup(s)
    return results


def all_setup_files(paths: list[str] | None = None) -> list[Path]:
    """Setup-Dateien; Übersetzungs-Begleitdateien (*.en.yaml) werden ausgelassen."""
    from .i18n import is_translation_file
    if paths:
        out = []
        for p in map(Path, paths):
            out += sorted(p.rglob("*.yaml")) if p.is_dir() else [p]
    else:
        out = sorted(SETUPS.rglob("*.yaml"))
    return [p for p in out if not is_translation_file(p)]
