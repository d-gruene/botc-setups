---
name: skript-hinzufuegen
description: Bindet ein weiteres Skript (z. B. Sects & Violets oder ein Custom-Script) in den Generator ein – Rollendaten, Lints, Eichung, Wissen, Tests. Nutzen bei "füge Skript X hinzu".
---

# Neues Skript hinzufügen

Branch: `framework/skript-<id>`.

1. **Rollendaten** `data/scripts/<id>/script.yaml` nach dem Muster von Trouble Brewing:
   - `script`: id (kebab-case), name, short, level, min_recommended_players, wiki, recommended_travellers
   - `roles`: id, name, team, summary (eigene Worte!), wakes, ggf. `setup: {outsiders: [...]}`,
     `requires: drunk_as|lunatic_as`, `tags` (z. B. `not_bluffable`, `can_end_game_early`), `weights`.
   - Neue Setup-Mechaniken (z. B. Vigormortis/Fang Gu Outsider-Änderungen, Marionette, Legion,
     „extra Minion“): erst in `tools/botc/rules.py` modellieren und testen, dann verwenden.
     Bis dahin: Rolle mit `tags: [unsupported_setup]` markieren und nicht in Setups verwenden.
   - Jinxes (Custom-Scripts): als `error`/`warning`-Lints in `lints.yaml` abbilden, Quelle angeben.
2. **Recherche**: Agent `recherche` → `knowledge/<id>.md` (Empfehlungen, Fallstricke, Spielerzahlen).
3. **Lints** `data/scripts/<id>/lints.yaml` aus der Recherche ableiten (jede mit `source`).
4. **Eichung**: `cd tools && python -m botc calibrate <id>`; mindestens ein offiziell empfohlenes Setup
   als Anker in `tests/test_calibration.py` aufnehmen und prüfen, dass es in das passende Profil fällt.
5. `config/generation.yaml → scripts` ergänzen, `python -m pytest -q`, PR `framework/skript-<id>`.
6. Danach Setups mit dem Skill `setups-erzeugen` erzeugen.
