"""Kommandozeile:  python -m botc <befehl>   (aus dem Ordner tools/ oder mit PYTHONPATH=tools)

  validate [pfade…]        Regeln, Lints, Profile und Metriken prüfen (Exit 1 bei Fehlern)
  score [pfade…] [--write] Balance-Index und Komplexität anzeigen bzw. in die Dateien schreiben
  fmt [pfade…]             Setup-Dateien kanonisch formatieren (inkl. Metriken)
  candidates --script S --players N --difficulty D [-k 5] [--seed 1] [--avoid a,b] [--require a,b]
                           legale Kandidaten-Beutel als Startpunkt für den Designer
  nightorder [pfade…]      Gerüst für storyteller_notes.first_night in korrekter Reihenfolge
  calibrate [skript…]      Vergleichsverteilung (data/scripts/<id>/calibration.json) neu berechnen
  coverage                 Welche Skript/Spielerzahl-Kombinationen fehlen noch?
  site --out DIR           statische Webseite (GitHub Pages) erzeugen
  fetch-assets [--lang de] Rollennamen-Übersetzung und Token-Bild-URLs aus offiziellen Quellen abrufen
  i18n sync [pfade…]       englische Begleitdateien anlegen/abgleichen (fehlende/veraltete Felder leeren)
  i18n check [pfade…]      fehlende oder veraltete Übersetzungen auflisten (Exit 1, falls welche fehlen)
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import io as sio
from .balance import calibrate, lean_label, metrics
from .data import SETUPS, load_config, load_script, script_ids
from .generate import candidates
from .validate import all_setup_files, load_file, validate_file


def cmd_validate(args) -> int:
    errors = warnings = acked = 0
    for path in all_setup_files(args.paths):
        for key, issues in validate_file(path).items():
            shown = [i for i in issues if args.verbose or i.level != "hint"]
            if not shown:
                continue
            print(key)
            for i in shown:
                print("   ", i)
            errors += sum(i.level == "error" for i in issues)
            warnings += sum(i.level == "warning" for i in issues)
            acked += sum(i.level == "warning" for i in issues) - sum(i.code == "E-UNACKNOWLEDGED" for i in issues)
    print(f"\n{errors} Fehler, {warnings} Warnungen (davon {acked} begründet quittiert)")
    return 1 if errors else 0


def _rewrite(path: Path, write_metrics: bool) -> None:
    doc, setups = load_file(path)
    for v, s in zip(doc.get("variants") or [], setups):
        try:
            m = metrics(load_script(s.script), s)
        except Exception as exc:  # noqa: BLE001
            print(f"{path}::{s.id}: {exc}")
            continue
        if write_metrics:
            v["metrics"] = {"balance_z": m["balance_z"], "complexity_pct": m["complexity_pct"]}
        print(f"{path.name} {s.id:28} z={m['balance_z']:+.2f} ({lean_label(m['balance_z'])}), Komplexität P{m['complexity_pct']}")
    if write_metrics:
        sio.write(path, doc)


def cmd_score(args) -> int:
    for p in all_setup_files(args.paths):
        _rewrite(p, args.write)
    return 0


def cmd_fmt(args) -> int:
    for p in all_setup_files(args.paths):
        _rewrite(p, True)
    return 0


def cmd_candidates(args) -> int:
    existing = []
    f = SETUPS / args.script / f"{args.players:02d}-spieler.yaml"
    if f.exists():
        existing = load_file(f)[1]
    res = candidates(args.script, args.players, args.difficulty, existing, k=args.k, seed=args.seed,
                     avoid=set(filter(None, args.avoid.split(","))), require=set(filter(None, args.require.split(","))),
                     allow_warnings=args.allow_warnings)
    if not res:
        print("Keine passenden Kandidaten gefunden – Profil lockern oder Seed ändern.")
        return 1
    for c in res:
        s, m = c["setup"], c["metrics"]
        print(f"--- score {c['score']}  z={m['balance_z']:+.2f} ({lean_label(m['balance_z'])})  Komplexität P{m['complexity_pct']}")
        print(f"  townsfolk: {s.townsfolk}\n  outsiders: {s.outsiders}\n  minions:   {s.minions}\n  demon:     {s.demon}")
        if s.drunk_as:
            print(f"  drunk_as:  {s.drunk_as}")
        if s.lunatic_as:
            print(f"  lunatic_as: {s.lunatic_as}")
        print(f"  bluffs (Vorschlag): {s.bluffs['recommended']}")
        for l in c["lints"]:
            print(f"  {l}")
    return 0


def cmd_nightorder(args) -> int:
    from .rules import night1_skeleton
    for p in all_setup_files(args.paths):
        _, setups = load_file(p)
        for s in setups:
            print(f"# {s.id}")
            for line in night1_skeleton(load_script(s.script), s):
                print(f"- {line}")
    return 0


def cmd_calibrate(args) -> int:
    for sid in args.scripts or script_ids():
        cal = calibrate(load_script(sid))
        print(sid, {k: (v["raw_mean"], v["raw_sd"]) for k, v in cal["players"].items()})
    return 0


def cmd_coverage(args) -> int:
    cfg = load_config()
    missing = 0
    for sid in cfg["scripts"]:
        for n in range(cfg["players"]["min"], cfg["players"]["max"] + 1):
            f = SETUPS / sid / f"{n:02d}-spieler.yaml"
            state = "fehlt"
            if f.exists():
                _, setups = load_file(f)
                state = f"{len(setups)} Varianten (" + ", ".join(s.status for s in setups) + ")"
            else:
                missing += 1
            print(f"{sid:18} {n:2}  {state}")
    print(f"\n{missing} Dateien fehlen")
    return 0


def cmd_site(args) -> int:
    from .site import build
    build(Path(args.out))
    return 0


def cmd_fetch_assets(args) -> int:
    from .assets import fetch
    missing, counts = fetch(args.lang)
    print(f"{counts['names']} Namen ({args.lang}), {counts['icons']} Bild-URLs abgerufen")
    for k, v in missing.items():
        if v:
            print(f"  {k}: {', '.join(v)}")
    return 0


def cmd_i18n(args) -> int:
    from . import i18n
    files = all_setup_files(args.paths)
    # Rollen-Zusammenfassungen nur ohne Pfadangabe – so kollidieren parallele Läufe auf Einzeldateien nicht
    scripts = [] if args.paths else script_ids()
    problems, todo = [], 0
    for sid in scripts:
        if args.action == "sync":
            todo += i18n.sync_roles(sid)
        problems += [f"{i18n.role_translation_path(sid)}: {p}" for p in i18n.check_roles(sid)]
    for f in files:
        _, setups = load_file(f)
        if args.action == "sync":
            todo += i18n.sync_setup_file(f, setups)
        problems += [f"{i18n.translation_path(f)}: {p}" for p in i18n.check_setup_file(f, setups)]
    for p in problems:
        print(p)
    print(f"\n{len(problems)} Felder ohne gültige Übersetzung")
    return 1 if problems and args.action == "check" else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="botc")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("validate"); p.add_argument("paths", nargs="*"); p.add_argument("-v", "--verbose", action="store_true"); p.set_defaults(f=cmd_validate)
    p = sub.add_parser("score"); p.add_argument("paths", nargs="*"); p.add_argument("--write", action="store_true"); p.set_defaults(f=cmd_score)
    p = sub.add_parser("fmt"); p.add_argument("paths", nargs="*"); p.set_defaults(f=cmd_fmt)
    p = sub.add_parser("candidates")
    p.add_argument("--script", required=True); p.add_argument("--players", type=int, required=True)
    p.add_argument("--difficulty", required=True); p.add_argument("-k", type=int, default=5); p.add_argument("--seed", type=int, default=1)
    p.add_argument("--avoid", default=""); p.add_argument("--require", default="")
    p.add_argument("--allow-warnings", action="store_true"); p.set_defaults(f=cmd_candidates)
    p = sub.add_parser("nightorder"); p.add_argument("paths", nargs="*"); p.set_defaults(f=cmd_nightorder)
    p = sub.add_parser("calibrate"); p.add_argument("scripts", nargs="*"); p.set_defaults(f=cmd_calibrate)
    p = sub.add_parser("coverage"); p.set_defaults(f=cmd_coverage)
    p = sub.add_parser("site"); p.add_argument("--out", default="_site"); p.set_defaults(f=cmd_site)
    p = sub.add_parser("i18n"); p.add_argument("action", choices=["sync", "check"]); p.add_argument("paths", nargs="*"); p.set_defaults(f=cmd_i18n)
    p = sub.add_parser("fetch-assets"); p.add_argument("--lang", default="de"); p.set_defaults(f=cmd_fetch_assets)
    args = ap.parse_args(argv)
    return args.f(args)


if __name__ == "__main__":
    sys.exit(main())
