# botc-setups – Anweisungen für Claude

Dieses Repository erzeugt, prüft und versioniert Setups (Rollen-Beutel) für *Blood on the Clocktower*.
Sprache für Inhalte, Commits und PRs: **Deutsch**. Rollennamen bleiben **englisch** (offizielle Namen),
IDs sind die Kleinbuchstaben-IDs aus `data/scripts/<skript>/script.yaml`. Deutsche Rollennamen gibt es nur in der
Anzeige der Webseite (`data/i18n/de.yaml`, aus dem offiziellen Übersetzungsportal abgerufen, nie von Hand pflegen).
Die Webseite ist komplett zweisprachig (DE/EN): Englische Fassungen der Freitexte liegen in Begleitdateien
`*.en.yaml` (siehe unten); die CI schlägt fehl, wenn eine Übersetzung fehlt oder veraltet ist.

## Grundsätze

1. **Regeln vor Kreativität.** Ein Setup, das `python -m botc validate` nicht besteht, existiert nicht.
   Niemals Verteilungen, Setup-Modifikatoren oder Fähigkeiten aus dem Gedächtnis behaupten – im Zweifel
   im offiziellen Wiki nachlesen (Link steht pro Rolle in den Daten) und die Quelle notieren.
2. **Trennung von Erzeugen und Prüfen.** Der `setup-designer` schreibt, der `regel-pruefer` und der
   `balance-kritiker` prüfen unabhängig, ohne die Begründung des Designers als Wahrheit zu übernehmen.
3. **Warnungen werden nicht versteckt.** Jede ausgelöste Warnung muss in `acknowledged_lints` mit einer
   echten Begründung stehen – sonst schlägt CI fehl. Lieber ein anderes Setup wählen als schönreden.
4. **Die Heuristik ist eine Orientierung**, keine Wahrheit (siehe `knowledge/balance-heuristik.md`).
   Wenn sie einem fundierten Urteil widerspricht: im Setup begründen und ggf. ein Issue/PR für die
   Gewichte vorschlagen – nicht stillschweigend Gewichte ändern, damit ein Setup durchkommt.
5. **Keine offiziellen Fähigkeitstexte kopieren.** Zusammenfassungen in eigenen Worten, Links zum Wiki.
6. **Token sparen:** Die KI-Spielsimulation ist standardmäßig aus (`config/generation.yaml →
   simulation.enabled: false`). Nur starten, wenn der Nutzer es ausdrücklich verlangt.

## Werkzeuge (immer aus `tools/` aufrufen oder mit `PYTHONPATH=tools`)

```bash
cd tools
python -m botc validate [pfad]          # Regeln, Lints, Profile, Metriken
python -m botc candidates --script trouble-brewing --players 9 --difficulty einsteiger -k 5
python -m botc fmt [pfad]               # Metriken eintragen + kanonisch formatieren
python -m botc coverage                 # Was fehlt noch?
python -m botc calibrate && python -m botc fmt ../setups ../tests/fixtures   # nach Änderung von Gewichten/Lints
python -m botc site --out ../_site     # Webseite lokal bauen (offline)
python -m botc fetch-assets             # nach neuen Rollen: deutsche Namen + Token-Bild-URLs abrufen (Netz)
python -m botc i18n sync [pfad]         # englische Begleitdateien anlegen/abgleichen (veraltete Felder leeren)
python -m botc i18n check [pfad]        # fehlende/veraltete Übersetzungen auflisten
cd .. && python -m pytest -q            # Tests inkl. Eichung an TPI-Empfehlungen
```

## Struktur

| Pfad | Inhalt |
|---|---|
| `data/rules/player-counts.yaml` | offizielle Verteilung nach Spielerzahl |
| `data/scripts/<skript>/script.yaml` | Rollen, Teams, Setup-Modifikatoren, Gewichte |
| `data/scripts/<skript>/lints.yaml` | skriptspezifische Prüfregeln (error/warning/hint) |
| `data/scripts/<skript>/calibration.json` | Vergleichsverteilung (generiert) |
| `data/i18n/de.yaml` | deutsche Rollennamen (offizielles Übersetzungsportal, generiert) |
| `data/scripts/<skript>/script.en.yaml` | englische Rollen-Zusammenfassungen (Begleitdatei) |
| `data/icons.yaml` | Token-Bild-URLs aus dem offiziellen Wiki (generiert; Bilder liegen nicht im Repo) |
| `knowledge/` | recherchierte Empfehlungen mit Quellen + eigene Überlegungen |
| `setups/<skript>/<NN>-spieler.yaml` | Ergebnisse: 2–6 Varianten je Spielerzahl (Standard 3) |
| `setups/<skript>/<NN>-spieler.en.yaml` | englische Freitexte je Variante (Agent `uebersetzer`, Fingerabdruck `src`) |
| `reviews/<skript>/<NN>-spieler.md` | Prüfberichte von Regel-Prüfer und Balance-Kritiker |
| `simulations/` | Berichte der (optionalen) KI-Simulation |
| `.claude/agents/`, `.claude/skills/` | Agenten und Arbeitsabläufe |

## Setup-Format

Siehe `knowledge/setup-format.md`. Kurz: pro Variante `id`, `title`, `difficulty`
(einsteiger | fortgeschritten | experte), `status` (entwurf | geprueft | freigegeben), `characters`,
ggf. `drunk_as` / `lunatic_as`, `travellers`, `bluffs` (3 empfohlene + Hinweise), `rationale`,
`storyteller_notes` (first_night, watch_out, tips), `acknowledged_lints`, `sources`, `metrics` (generiert).

## Branching & Review (verbindlich)

- `main` ist geschützt; nur per PR. Was in `main` ist, wird auf GitHub Pages veröffentlicht.
- Tooling/Daten/Agenten: Branch `framework/<thema>`.
- Setups: Branch `setups/<skript>/<von>-<bis>` (Blöcke 06-10, 11-15, 16-20) → ein PR je Block.
- Simulationen: Branch `simulation/<skript>-<NN>-<kurzname>`.
- Status: Designer setzt `entwurf`; nach bestandener Prüfung durch beide Prüfagenten `geprueft`.
  **`freigegeben` setzt ausschließlich der Mensch** (David) im Review.
- Commits klein und thematisch: ein Commit pro Spielerzahl („TB 09: 3 Varianten“), Prüfberichte im selben Commit.
