---
name: spiel-simulieren
description: OPTIONAL, standardmäßig deaktiviert. Startet die KI-Spielsimulation für ausgewählte Setup-Varianten. Nur nutzen, wenn der Nutzer ausdrücklich eine Simulation verlangt – verbraucht viele Tokens.
---

# Spiel simulieren (manuell)

1. Prüfe `config/generation.yaml → simulation`. Ist `enabled: false`, nur fortfahren, wenn der Nutzer
   die Simulation in dieser Unterhaltung ausdrücklich angefordert hat. Nenne vorher, wie viele
   Partien laufen (Varianten × `games_per_setup`, höchstens `max_setups_per_run` Varianten).
2. Branch `simulation/<skript>-<NN>-<kurzname>` anlegen.
3. Pro Partie Agent `spiel-simulator` mit Pfad + Varianten-ID + Seed starten.
4. Ergebnisse zusammenfassen; auffällige Befunde als Kommentar in `reviews/<skript>/<NN>-spieler.md`
   (Abschnitt `## Simulation`) verlinken. Commit + PR.

Alternative ohne lokale Sitzung: GitHub-Workflow **„Simulation (manuell)“** (workflow_dispatch),
benötigt das Repository-Secret `ANTHROPIC_API_KEY`.
