"""Harte Regelprüfung (Spielregeln) und Auswertung der Skript-Lints."""
from __future__ import annotations

from dataclasses import dataclass
from itertools import product

from .data import EVIL_TEAMS, GOOD_TEAMS, Script, base_distribution, load_config, load_counts
from .model import DIFFICULTIES, STATUSES, Setup


@dataclass
class Issue:
    level: str  # error | warning | hint
    code: str
    message: str
    shift: float = 0.0
    source: str | None = None

    def __str__(self) -> str:
        return f"[{self.level.upper():7}] {self.code}: {self.message}"


def allowed_outsider_counts(script: Script, players: int, in_play_ids: list[str]) -> set[int]:
    """Alle zulässigen Outsider-Anzahlen nach Setup-Modifikatoren (Baron, Godfather …)."""
    base = base_distribution(players)["outsiders"]
    mods = [script.roles[r].outsider_mods for r in in_play_ids if r in script.roles and script.roles[r].outsider_mods]
    results = set()
    for combo in product(*mods) if mods else [()]:
        n = base + sum(combo)
        if 0 <= n <= len(script.by_team("outsider")):
            results.add(n)
    if mods and not results:
        # z. B. Godfather bei 0 Basis-Outsidern: -1 unmöglich → nur +1 bleibt (bereits oben enthalten)
        pass
    return results


def expected_counts(script: Script, players: int, minions: list[str], demon: str) -> list[dict]:
    """Liste möglicher Verteilungen (mehrere bei Godfather)."""
    dist = base_distribution(players)
    core = min(players, load_counts()["max_core_players"])
    out = []
    for o in sorted(allowed_outsider_counts(script, players, [*minions, demon])):
        out.append({
            "townsfolk": core - dist["minions"] - dist["demons"] - o,
            "outsiders": o,
            "minions": dist["minions"],
            "demons": dist["demons"],
            "travellers": dist["travellers"],
        })
    return out


def check_rules(script: Script, s: Setup) -> list[Issue]:
    issues: list[Issue] = []
    E = lambda code, msg: issues.append(Issue("error", code, msg))  # noqa: E731
    W = lambda code, msg: issues.append(Issue("warning", code, msg))  # noqa: E731

    counts = load_counts()
    if not (5 <= s.players <= counts["max_players"]):
        E("E-PLAYERS", f"Spielerzahl {s.players} außerhalb 5–{counts['max_players']}")
        return issues

    # Rollen existieren, passen zum Team, keine Duplikate
    team_map = {"townsfolk": s.townsfolk, "outsider": s.outsiders, "minion": s.minions, "demon": [s.demon] if s.demon else []}
    for team, ids in team_map.items():
        for rid in ids:
            if rid not in script.roles:
                E("E-UNKNOWN", f"'{rid}' gehört nicht zu {script.name}")
            elif script.roles[rid].team != team:
                E("E-TEAM", f"'{rid}' ist {script.roles[rid].team}, steht aber bei {team}")
    dupes = {r for r in s.in_play if s.in_play.count(r) > 1}
    if dupes:
        E("E-DUPLICATE", f"Doppelte Rollen: {', '.join(sorted(dupes))}")
    if not s.demon:
        E("E-DEMON", "Kein Dämon angegeben")

    if any(i.level == "error" for i in issues):
        return issues

    # Verteilung
    options = expected_counts(script, s.players, s.minions, s.demon)
    actual = {"townsfolk": len(s.townsfolk), "outsiders": len(s.outsiders), "minions": len(s.minions), "demons": 1}
    if not any(all(o[k] == actual[k] for k in actual) for o in options):
        exp = " oder ".join(f"{o['townsfolk']}/{o['outsiders']}/{o['minions']}/{o['demons']}" for o in options) or "keine gültige"
        E("E-COUNTS", f"Verteilung {actual['townsfolk']}/{actual['outsiders']}/{actual['minions']}/1 (TF/OS/Min/Dem), erwartet {exp}")

    # Drunk / Lunatic
    for rid in s.in_play:
        req = script.roles[rid].requires
        if req == "drunk_as":
            fake = s.drunk_as
            if not fake or fake not in script.roles or script.roles[fake].team != "townsfolk":
                E("E-DRUNK", "Drunk im Spiel: 'drunk_as' muss eine Townsfolk-Rolle des Skripts sein")
            elif fake in s.in_play:
                E("E-DRUNK", f"'drunk_as' ({fake}) darf nicht tatsächlich im Spiel sein")
        if req == "lunatic_as":
            fake = s.lunatic_as
            if not fake or fake not in script.roles or script.roles[fake].team != "demon":
                E("E-LUNATIC", "Lunatic im Spiel: 'lunatic_as' muss ein Dämon des Skripts sein")
    if s.drunk_as and "drunk" not in s.in_play:
        E("E-DRUNK", "'drunk_as' gesetzt, aber kein Drunk im Spiel")
    if s.lunatic_as and "lunatic" not in s.in_play:
        E("E-LUNATIC", "'lunatic_as' gesetzt, aber kein Lunatic im Spiel")

    # Demon-Bluffs
    rec = list((s.bluffs or {}).get("recommended") or [])
    if s.players >= 7 and len(rec) != 3:
        E("E-BLUFFS", f"Genau 3 empfohlene Demon-Bluffs nötig (gefunden: {len(rec)})")
    if s.players < 7 and rec:
        E("E-BLUFFS", "Unter 7 Spielern bekommt der Dämon offiziell keine Bluffs – recommended muss leer sein (Tipps in bluffs.notes)")
    for b in rec + list((s.bluffs or {}).get("alternatives") or []):
        if b not in script.roles or script.roles[b].team not in GOOD_TEAMS:
            E("E-BLUFFS", f"Bluff '{b}' ist keine gute Rolle des Skripts")
        elif b in s.in_play:
            E("E-BLUFFS", f"Bluff '{b}' ist im Spiel – Bluffs müssen außerhalb des Spiels sein")
        elif "not_bluffable" in script.roles[b].tags:
            E("E-BLUFFS", f"'{b}' kann nicht geblufft werden (niemand weiß, dass er diese Rolle hat)")
    if len(set(rec)) != len(rec):
        E("E-BLUFFS", "Doppelte Demon-Bluffs")
    if s.demon == "zombuul" and "fool" in rec:
        E("E-BLUFFS", "Fool ist kein Bluff für den Zombuul – sein Scheintod wird als Tod verkündet")
    if s.drunk_as and s.drunk_as in rec:
        W("W-BLUFF-DRUNK", f"Bluff '{s.drunk_as}' ist zugleich die Scheinrolle des Drunk – führt zu einer Doppel-Behauptung")

    # Traveller
    need = base_distribution(s.players)["travellers"]
    t = s.travellers or {}
    if int(t.get("count", 0)) != need:
        E("E-TRAVELLERS", f"{need} Traveller nötig (angegeben: {t.get('count', 0)})")
    for tr in t.get("pool") or []:
        if tr not in script.roles or script.roles[tr].team != "traveller":
            W("W-TRAVELLER-FOREIGN", f"Traveller '{tr}' ist nicht für {script.name} empfohlen")
    if need:
        if len(t.get("pool") or []) < need:
            E("E-TRAVELLERS", "Traveller-Pool muss mindestens so groß sein wie die Traveller-Anzahl")
        max_evil = int(t.get("evil_max", 0))
        limit = max(1, round(need * counts["traveller_evil_share"] + 0.49))
        if max_evil > limit:
            W("W-TRAVELLER-EVIL", f"Bis zu {max_evil} böse Traveller – Richtwert ist etwa ein Drittel ({limit})")

    # Pflichtfelder
    if s.difficulty not in DIFFICULTIES:
        E("E-FIELD", f"difficulty muss eines von {DIFFICULTIES} sein")
    if s.status not in STATUSES:
        E("E-FIELD", f"status muss eines von {STATUSES} sein")
    for fld in ("id", "title", "rationale"):
        if not getattr(s, fld).strip():
            E("E-FIELD", f"Feld '{fld}' fehlt")
    notes = s.storyteller_notes or {}
    for fld in ("first_night", "watch_out", "tips"):
        if not notes.get(fld):
            E("E-FIELD", f"storyteller_notes.{fld} fehlt")
    if not (s.bluffs or {}).get("notes"):
        E("E-FIELD", "bluffs.notes fehlt")

    if s.players < script.min_recommended_players:
        issues.append(Issue("hint", "H-BELOW-RECOMMENDED", f"{script.name} ist offiziell erst ab {script.min_recommended_players} Spielern empfohlen"))
    return issues


# Pseudo-Positionen der Pflichtschritte in Nacht 1 (relativ zu den Positionen aus townsquare):
# Minion-Info vor dem Lunatic (8), Dämon-Info danach und vor dem Sailor (11).
NIGHT1_STEPS = {"minion-info": 5, "dämon-info": 9, "minion- und dämon-info": 5}


def night1_position(script: Script, s: Setup, item: str) -> tuple[int, str] | None:
    """Ermittelt die Nacht-1-Position eines Notizpunkts anhand seines Anfangs ('<Rolle> - …')."""
    head = item.split(" - ")[0].split(":")[0].strip().lower()
    for key, pos in NIGHT1_STEPS.items():
        if head.startswith(key):
            return pos, key
    for r in sorted(script.roles.values(), key=lambda r: -len(r.name)):
        if head.startswith(r.name.lower()):
            if r.id == "drunk" and s.drunk_as in script.roles:
                fake = script.roles[s.drunk_as]
                return fake.night_first, f"drunk (als {fake.name})"
            return r.night_first, r.name
    return None


def check_first_night(script: Script, s: Setup) -> list[Issue]:
    """Reihenfolge der Notizen für Nacht 1 und nur tatsächlich aktive Rollen."""
    issues, last, last_name = [], -1, ""
    items = (s.storyteller_notes or {}).get("first_night") or []
    for item in items:
        found = night1_position(script, s, str(item))
        if not found:
            issues.append(Issue("error", "E-NIGHT1-FORMAT", f"Nacht-1-Punkt muss mit Rollenname oder 'Minion-Info'/'Dämon-Info' beginnen: {item!r}"))
            continue
        pos, name = found
        if pos == 0:
            issues.append(Issue("error", "E-NIGHT1-ROLE", f"'{name}' wacht in Nacht 1 nicht auf, steht aber in first_night"))
            continue
        if pos < last:
            issues.append(Issue("error", "E-NIGHT1-ORDER", f"'{name}' muss in Nacht 1 vor '{last_name}' kommen"))
        last, last_name = pos, name
    named = {night1_position(script, s, str(i))[1] for i in items if night1_position(script, s, str(i))}
    for line in night1_skeleton(script, s):
        key = night1_position(script, s, line)[1]
        if key not in named and key not in NIGHT1_STEPS:
            issues.append(Issue("error", "E-NIGHT1-MISSING", f"'{key}' wacht in Nacht 1 auf, fehlt aber in first_night"))
    if s.players < 7 and any(night1_position(script, s, str(i)) and night1_position(script, s, str(i))[1] in NIGHT1_STEPS for i in items):
        issues.append(Issue("error", "E-NIGHT1-INFO", "Unter 7 Spielern gibt es keine Minion-/Dämon-Info"))
    if s.players >= 7 and not any(night1_position(script, s, str(i)) and night1_position(script, s, str(i))[1] in NIGHT1_STEPS for i in items):
        issues.append(Issue("error", "E-NIGHT1-INFO", "Ab 7 Spielern gehören Minion-Info und Dämon-Info (inkl. Bluffs) in first_night"))
    return issues


def night1_skeleton(script: Script, s: Setup) -> list[str]:
    steps = []
    if s.players >= 7:
        steps += [(5, "Minion-Info - Minions erfahren, wer der Dämon ist (und einander)."),
                  (9, "Dämon-Info - Dämon erfährt seine Minions und drei Bluffs."
                      + (" Ist ein Lunatic im Spiel: dem Dämon den Lunatic-Token zeigen und auf den Lunatic deuten."
                         + (" Danach auf den vom Lunatic gewählten Spieler deuten."
                            if s.lunatic_as in script.roles and script.roles[s.lunatic_as].night_first else "")
                         if "lunatic" in s.in_play else ""))]
    for rid in s.in_play:
        r = script.roles[rid]
        if rid == "drunk" and s.drunk_as in script.roles:
            f = script.roles[s.drunk_as]
            if f.night_first:
                steps.append((f.night_first, f"Drunk - glaubt, {f.name} zu sein; wie {f.name} wecken, Info darf falsch sein."))
        elif rid == "lunatic" and s.lunatic_as in script.roles and script.roles[s.lunatic_as].night_first:
            fake = script.roles[s.lunatic_as]
            steps.append((r.night_first, r.night1_text + f" Als Schein-{fake.name} einen Spieler wählen lassen und markieren (keine Wirkung)."))
        elif r.night_first:
            steps.append((r.night_first, r.night1_text or f"{r.name} - "))
    return [t for _, t in sorted(steps)]


def _cond(script: Script, s: Setup, when: dict) -> bool:
    ip = set(s.in_play)
    if "all" in when and not all(r in ip for r in when["all"]):
        return False
    if "any" in when and not any(r in ip for r in when["any"]):
        return False
    if "none" in when and any(r in ip for r in when["none"]):
        return False
    if "players_min" in when and s.players < when["players_min"]:
        return False
    if "players_max" in when and s.players > when["players_max"]:
        return False
    if "difficulty" in when and s.difficulty not in when["difficulty"]:
        return False
    if "outsiders_min" in when and len(s.outsiders) < when["outsiders_min"]:
        return False
    if "outsiders_max" in when and len(s.outsiders) > when["outsiders_max"]:
        return False
    if "count" in when:
        c = sum(1 for r in when["count"]["roles"] if r in ip)
        if "min" in when["count"] and c < when["count"]["min"]:
            return False
        if "max" in when["count"] and c > when["count"]["max"]:
            return False
    return True


def check_lints(script: Script, s: Setup) -> list[Issue]:
    out = []
    for lint in script.lints:
        if _cond(script, s, lint.get("when", {})):
            out.append(Issue(lint["level"], lint["id"], lint["message"], float(lint.get("shift", 0)), lint.get("source")))
    return out


def lint_shift(script: Script, s: Setup) -> float:
    return sum(i.shift for i in check_lints(script, s))


def team_of(script: Script, rid: str) -> str:
    return script.roles[rid].team


def is_good(script: Script, rid: str) -> bool:
    return team_of(script, rid) in GOOD_TEAMS


def is_evil(script: Script, rid: str) -> bool:
    return team_of(script, rid) in EVIL_TEAMS


def variant_distance(a: Setup, b: Setup) -> float:
    sa, sb = set(a.in_play), set(b.in_play)
    return 1 - len(sa & sb) / len(sa | sb)


def profile(difficulty: str) -> dict:
    return load_config()["profiles"][difficulty]
