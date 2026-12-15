"""Balance-Heuristik.

Bewusst einfach und transparent:
  gut   = Σ (info + protection + utility − risk) aller guten Rollen im Spiel
  böse  = Σ power der bösen Rollen + Σ misinfo aller Rollen im Spiel
  roh   = gut − böse + Σ shift der zutreffenden Lints
Der Rohwert wird mit allen zulässigen Zufalls-Setups derselben Spielerzahl verglichen
(z-Wert). 0 heißt: so ausgewogen wie ein durchschnittlicher legaler Beutel. Positiv = eher
gut-lastig, negativ = eher böse-lastig. Die Komplexität wird als Perzentil angegeben.

Das ist eine Orientierung für Reviews, keine Wahrheit – siehe knowledge/balance-heuristik.md.
"""
from __future__ import annotations

import json
import random
import statistics
from bisect import bisect_left, bisect_right

from .data import Script, base_distribution, calibration_path, load_counts
from .model import Setup
from .rules import expected_counts, lint_shift

SAMPLES = 4000
SEED = 20261215
# Anteil, mit dem Beutel mit Setup-Modifikator (Baron, Godfather) in den Vergleichsmaßstab eingehen.
# Uniform gezogen wären es bei 13–15 Spielern 75 % (drei von vier Minion-Kombinationen) – das verschob
# den Maßstab stark (Praxistest 2). 25 % entspricht dem Anteil bei einem Minion-Platz und lässt die
# TPI-Eichung (9 Spieler) unverändert.
MODIFIER_WEIGHT = 0.25


def raw_scores(script: Script, s: Setup, with_lints: bool = True) -> dict:
    good = evil = complexity = 0.0
    for rid in s.in_play:
        r = script.roles[rid]
        complexity += r.w("complexity")
        misinfo = r.w("misinfo")
        if r.requires == "drunk_as" and s.drunk_as in script.roles:
            # Ein Drunk stört so stark, wie die Rolle wert wäre, die er zu haben glaubt
            fake = script.roles[s.drunk_as]
            misinfo = 1 + (fake.w("info") + fake.w("protection") + fake.w("utility")) / 2
        evil += misinfo
        if r.team in ("townsfolk", "outsider"):
            good += r.w("info") + r.w("protection") + r.w("utility") - r.w("risk")
        else:
            evil += r.w("power")
    shift = lint_shift(script, s) if with_lints else 0.0
    return {"good": good, "evil": evil, "raw": good - evil + shift, "complexity": complexity}


def random_setup(script: Script, players: int, rng: random.Random) -> Setup:
    dist = base_distribution(players)
    demon = rng.choice(script.by_team("demon")).id
    minions = [r.id for r in rng.sample(script.by_team("minion"), dist["minions"])]
    option = rng.choice(expected_counts(script, players, minions, demon))
    outsiders = [r.id for r in rng.sample(script.by_team("outsider"), option["outsiders"])]
    townsfolk = [r.id for r in rng.sample(script.by_team("townsfolk"), option["townsfolk"])]
    s = Setup.bare(script.id, players, {"townsfolk": townsfolk, "outsider": outsiders, "minion": minions}, demon)
    tf_out = [r.id for r in script.by_team("townsfolk") if r.id not in townsfolk]
    if "drunk" in outsiders and tf_out:
        s.drunk_as = rng.choice(tf_out)
    if "lunatic" in outsiders:
        s.lunatic_as = rng.choice(script.by_team("demon")).id
    return s


def calibrate(script: Script, samples: int = SAMPLES) -> dict:
    rng = random.Random(SEED)
    out = {"script": script.id, "samples": samples, "seed": SEED, "players": {}}
    core_max = load_counts()["max_core_players"]
    modifiers = {r.id for r in script.roles.values() if r.outsider_mods}
    for n in range(5, core_max + 1):
        raws, comps = [], []
        strata: dict[bool, list[float]] = {True: [], False: []}
        comp_flags: list[tuple[float, bool]] = []
        for _ in range(samples):
            s = random_setup(script, n, rng)
            sc = raw_scores(script, s)
            raws.append(sc["raw"])
            comps.append(sc["complexity"])
            strata[bool(modifiers & set(s.minions))].append(sc["raw"])
            comp_flags.append((sc["complexity"], bool(modifiers & set(s.minions))))
        if strata[True] and strata[False]:
            mean = MODIFIER_WEIGHT * statistics.fmean(strata[True]) + (1 - MODIFIER_WEIGHT) * statistics.fmean(strata[False])
        else:
            mean = statistics.fmean(raws)
        # Komplexitäts-Referenz ebenso gewichten: Modifikator-Beutel auf MODIFIER_WEIGHT begrenzen
        mod_c = [c for c, m in comp_flags if m]
        plain_c = [c for c, m in comp_flags if not m]
        if mod_c and plain_c:
            keep = int(len(plain_c) * MODIFIER_WEIGHT / (1 - MODIFIER_WEIGHT))
            ref = plain_c + mod_c[:keep] if keep <= len(mod_c) else plain_c + mod_c
        else:
            ref = comps
        out["players"][str(n)] = {
            "raw_mean": round(mean, 4),
            "raw_sd": round(statistics.pstdev(raws), 4),
            "complexity_sorted": sorted(round(c, 2) for c in ref)[:: max(1, len(ref) // 200)],
        }
    calibration_path(script.id).write_text(json.dumps(out, indent=1), encoding="utf-8")
    return out


def load_calibration(script: Script) -> dict:
    p = calibration_path(script.id)
    if not p.exists():
        return calibrate(script)
    return json.loads(p.read_text(encoding="utf-8"))


def metrics(script: Script, s: Setup) -> dict:
    cal = load_calibration(script)["players"][str(min(s.players, load_counts()["max_core_players"]))]
    sc = raw_scores(script, s)
    z = (sc["raw"] - cal["raw_mean"]) / cal["raw_sd"] if cal["raw_sd"] else 0.0
    arr = cal["complexity_sorted"]
    # Mittlerer Rang, damit gleich komplexe Setups nicht am oberen Rand ihrer Stufe landen
    pct = 100.0 * (bisect_left(arr, sc["complexity"]) + bisect_right(arr, sc["complexity"])) / 2 / len(arr)
    return {
        "balance_z": round(z, 2),
        "complexity_pct": round(pct),
        "good_raw": sc["good"],
        "evil_raw": sc["evil"],
        "complexity_raw": sc["complexity"],
    }


def lean_label(z: float) -> str:
    if z >= 1.0:
        return "deutlich gut-lastig"
    if z >= 0.4:
        return "leicht gut-lastig"
    if z <= -1.0:
        return "deutlich böse-lastig"
    if z <= -0.4:
        return "leicht böse-lastig"
    return "ausgeglichen"
