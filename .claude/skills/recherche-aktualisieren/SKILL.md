---
name: recherche-aktualisieren
description: Aktualisiert die Wissensbasis in knowledge/ mit neuen Empfehlungen aus dem Netz und schlägt daraus Lints vor.
---

# Recherche aktualisieren

1. Branch `framework/recherche-<thema>`.
2. Agent `recherche` mit dem Thema (Skript, Rolle oder Frage) beauftragen.
3. Vorgeschlagene Lints prüfen; sinnvolle in `data/scripts/<id>/lints.yaml` übernehmen (mit `source`),
   dann `cd tools && python -m botc calibrate && cd .. && python -m pytest -q`.
4. `python -m botc validate` über alle Setups: neu ausgelöste Warnungen zeigen, welche Setups
   nachgebessert werden müssen → im PR auflisten.
