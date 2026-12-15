---
name: setups-erzeugen
description: Erzeugt geprüfte Setups für ein Skript und einen Spielerzahl-Block (z. B. Trouble Brewing 6–10) auf einem eigenen Branch, inklusive Regelprüfung, Balance-Kritik und PR. Nutzen bei "erstelle Setups für …".
---

# Setups erzeugen

Eingabe: Skript-ID (z. B. `trouble-brewing`) und Block (`06-10`, `11-15`, `16-20` oder einzelne Zahl).

## Ablauf

1. **Vorbedingungen**
   - `python -m pytest -q` muss grün sein (Regel-Engine + Eichung).
   - Existiert `knowledge/<skript>.md` nicht oder ist sie dünn → zuerst Agent `recherche` beauftragen.
   - Branch anlegen: `git switch -c setups/<skript>/<block>` (von aktuellem `main`).

2. **Pro Spielerzahl** (aufsteigend, damit der Designer die vorige Datei für Abwechslung kennt):
   1. Agent `setup-designer` → schreibt `setups/<skript>/<NN>-spieler.yaml` (Status `entwurf`).
   2. `cd tools && python -m botc validate ../setups/<skript>/<NN>-spieler.yaml` – bei Fehlern zurück an den Designer.
   3. Agent `regel-pruefer` (frischer Kontext, bekommt nur den Dateipfad).
   4. Agent `balance-kritiker` (frischer Kontext, bekommt nur den Dateipfad).
   5. Bei `DURCHGEFALLEN`/`ÜBERARBEITEN`: Designer mit dem Bericht überarbeiten lassen, dann 3–4 erneut.
      Höchstens **zwei** Überarbeitungsrunden; danach Variante ersetzen oder im PR als offen markieren.
   6. Wenn beide Prüfer bestanden haben: `status: geprueft` für diese Varianten setzen.
   7. Commit: `git add setups/<skript>/<NN>-spieler.yaml reviews/<skript>/<NN>-spieler.md`
      `git commit -m "<KÜRZEL> <NN>: <n> Varianten"`.

3. **Abschluss**
   - `python -m botc validate` (alles) und `python -m pytest -q`.
   - Push: `git push -u origin setups/<skript>/<block>`.
   - PR gegen `main` mit der Vorlage `.github/pull_request_template.md`; in der Beschreibung eine Tabelle
     Spielerzahl × Variante × Schwierigkeit × Balance × Urteil der Prüfer, plus offene Punkte.

## Regeln
- Simulation (`spiel-simulieren`) wird hier **nicht** aufgerufen, außer `simulation.enabled: true`
  in `config/generation.yaml` oder der Nutzer verlangt es ausdrücklich.
- `freigegeben` setzt nur der Mensch.
