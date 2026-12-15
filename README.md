# botc-setups

KI-gestützte, regelgeprüfte Setups für **Blood on the Clocktower** – aktuell für *Trouble Brewing* und
*Bad Moon Rising*, jeweils für 6 bis 20 Spieler in 2–3 Varianten (Einsteiger / Fortgeschritten / Experte).
Erweiterbar auf weitere Skripte.

**Fertige Setups:** https://d-gruene.github.io/botc-setups/ (nur Inhalte aus `main`)

## Wie entsteht ein Setup?

```
Recherche (knowledge/)  ──►  Kandidatensuche (botc candidates, deterministisch)
                                   │
                                   ▼
                       setup-designer (KI) schreibt 2–3 Varianten + Texte
                                   │
                                   ▼
          Regel-Engine (botc validate): Verteilung, Baron/Godfather, Drunk/Lunatic,
          Bluffs, Traveller, Lints, Profil-Bänder, Metriken  ──► Fehler? zurück
                                   │
                                   ▼
           regel-pruefer (KI, unabhängig)  +  balance-kritiker (KI, unabhängig)
                                   │                 ──► max. 2 Überarbeitungen
                                   ▼
               status: geprueft  →  Pull Request  →  Review durch dich
                                   │
                                   ▼
                     freigegeben → merge → GitHub Pages
         (optional, manuell: spiel-simulator – standardmäßig AUS)
```

Warum so viele Stufen? KI-Ergebnisse für BotC-Setups sind oft knapp daneben (falsche Outsider-Anzahl,
Bluffs im Spiel, erfundene Regeln). Deshalb sind die harten Regeln **in Code** gegossen und getestet,
und Erzeugen und Prüfen sind getrennt.

## Ordnerstruktur

| Pfad | Zweck |
|---|---|
| `config/generation.yaml` | Skripte, Spielerzahlen, Schwierigkeitsprofile, Simulation an/aus |
| `data/` | Verteilungstabelle, Rollendaten, Lints, Eichung je Skript, deutsche Rollennamen, Token-Bild-URLs |
| `knowledge/` | Recherchierte Empfehlungen (mit Quellen) und Projektgrundsätze |
| `setups/` | **Ergebnisse** – eine YAML-Datei je Skript und Spielerzahl, dazu `*.en.yaml` mit den englischen Texten |
| `reviews/` | Prüfberichte der KI-Prüfer je Datei |
| `simulations/` | Berichte der optionalen Simulation |
| `tools/botc/` | Python-Werkzeuge (Validierung, Heuristik, Kandidaten, Webseite) |
| `tests/` | Regeltests, Eichung an offiziellen Empfehlungen, Prüfung aller Setups |
| `.claude/agents/` | `setup-designer`, `regel-pruefer`, `balance-kritiker`, `uebersetzer`, `recherche`, `spiel-simulator` |
| `.claude/skills/` | `setups-erzeugen`, `setups-pruefen`, `skript-hinzufuegen`, `recherche-aktualisieren`, `spiel-simulieren` |

## Branching-Modell

| Branch | Inhalt | Review |
|---|---|---|
| `main` | geschützt, Quelle für GitHub Pages | nur per PR |
| `framework/<thema>` | Werkzeuge, Daten, Lints, Agenten | PR |
| `setups/<skript>/<block>` | Setups für 06-10, 11-15, 16-20 – ein Commit pro Spielerzahl | PR mit Übersichtstabelle |
| `simulation/<…>` | Simulationsberichte | PR |

Status je Variante: `entwurf` (KI) → `geprueft` (beide KI-Prüfer bestanden) → `freigegeben` (**nur du**).
Tipp: Pro PR kannst du einzelne Varianten freigeben und für andere Änderungen per Kommentar anfordern;
Claude Code arbeitet sie mit dem Skill `setups-pruefen` auf demselben Branch ab.

## Lokal benutzen

```bash
pip install -r requirements.txt
python -m pytest -q
cd tools
python -m botc validate                 # alles prüfen
python -m botc coverage                 # was fehlt
python -m botc candidates --script bad-moon-rising --players 11 --difficulty experte
python -m botc site --out ../_site      # Webseite lokal bauen
```

In Claude Code: „Erzeuge Setups für Trouble Brewing 11–15“ → Skill `setups-erzeugen`.

## Simulation (vorerst aus)
`config/generation.yaml → simulation.enabled: false`. Manuell starten: in Claude Code mit dem Skill
`spiel-simulieren` oder auf GitHub über **Actions → Simulation (manuell)** (benötigt das Secret
`ANTHROPIC_API_KEY`).

## Hinweise
Inoffizielles Fan-Projekt. *Blood on the Clocktower* © The Pandemonium Institute. Rollenbeschreibungen
sind eigene Kurzfassungen; maßgeblich sind Almanach und [offizielles Wiki](https://wiki.bloodontheclocktower.com/).
