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
   - Branch in einem **eigenen Worktree** anlegen: `git worktree add ../wt/<skript>-<block> -b setups/<skript>/<block> main`.
     Niemals im gemeinsamen Verzeichnis den Branch wechseln, solange Prüfagenten laufen (Praxistest 2:
     ein Branchwechsel ließ die Dateien unter einem laufenden Prüfer verschwinden).
     Agenten bekommen das Worktree-Verzeichnis als Arbeitsverzeichnis genannt.

2. **Entwurf pro Spielerzahl** (aufsteigend, damit der Designer die vorige Datei für Abwechslung kennt):
   Agent `setup-designer` → `setups/<skript>/<NN>-spieler.yaml` (Status `entwurf`), danach
   `cd tools && python -m botc validate ../setups/<skript>/<NN>-spieler.yaml` – bei Fehlern zurück an den Designer.
   Commit je Spielerzahl: `<KÜRZEL> <NN>: <n> Varianten (Entwurf)`.
3. **Prüfung pro Block** (spart Tokens, erlaubt Vergleich über Spielerzahlen):
   Agenten `regel-pruefer` und `balance-kritiker` parallel, je mit frischem Kontext und nur den Dateipfaden.
4. **Überarbeitung:** Bei `DURCHGEFALLEN`/`ÜBERARBEITEN` Designer mit dem Bericht korrigieren lassen, dann
   nur die betroffenen Dateien erneut prüfen. Höchstens **zwei** Runden; danach Variante ersetzen oder
   im PR als offen markieren.
5. Wenn beide Prüfer bestanden haben: `status: geprueft` setzen. Commit mit Prüfberichten:
   `<KÜRZEL> <von>-<bis>: Prüfung und Korrekturen`.
6. **Übersetzung** (erst nach der letzten inhaltlichen Änderung, sonst doppelte Arbeit):
   `cd tools && python -m botc i18n sync <dateien des blocks>`, dann Agent `uebersetzer` mit den Dateipfaden.
   `python -m botc i18n check <dateien>` muss 0 melden. Commit: `<KÜRZEL> <von>-<bis>: englische Texte`.

3. **Abschluss**
   - `python -m botc validate` (alles) und `python -m pytest -q`.
   - Push: `git push -u origin setups/<skript>/<block>`.
   - Nach dem ersten Push **nie mehr rebasen oder force-pushen**: neue Framework-Stände per
     `git merge framework/...` bzw. `git merge main` hereinholen, damit die PR-Historie erhalten bleibt.
   - PR **immer gegen `main`** (keine gestapelten PRs auf einen anderen Feature-Branch: GitHub stellt deren
     Ziel nach dem Merge nicht auf `main` um, und Pages läuft nie – Praxistest 4). Hängt der Block von einem
     offenen Framework-PR ab, im PR-Text darauf hinweisen und erst nach dessen Merge öffnen bzw. `main` mergen.
   - PR mit der Vorlage `.github/pull_request_template.md`; in der Beschreibung eine Tabelle
     Spielerzahl × Variante × Schwierigkeit × Balance × Urteil der Prüfer, plus offene Punkte.

## Regeln
- Simulation (`spiel-simulieren`) wird hier **nicht** aufgerufen, außer `simulation.enabled: true`
  in `config/generation.yaml` oder der Nutzer verlangt es ausdrücklich.
- `freigegeben` setzt nur der Mensch.
