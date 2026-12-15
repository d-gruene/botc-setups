# Setup-Dateiformat

Datei: `setups/<skript-id>/<NN>-spieler.yaml` (NN zweistellig), 2–6 Varianten (Standard 3).

```yaml
script: trouble-brewing
players: 9
variants:
  - id: tb-09-einsteiger            # <kürzel>-<NN>-<kurzname>, eindeutig
    title: Lernrunde mit Sicherheitsnetz
    difficulty: einsteiger          # einsteiger | fortgeschritten | experte
    status: entwurf                 # entwurf | geprueft | freigegeben (nur Mensch)
    characters:
      townsfolk: [chef, empath, fortuneteller, undertaker, monk]
      outsiders: [recluse, drunk]
      minions: [scarletwoman]
      demon: imp
    drunk_as: virgin                # Pflicht, wenn Drunk im Spiel (Townsfolk, nicht im Spiel)
    lunatic_as: null                # Pflicht, wenn Lunatic im Spiel (Dämon des Skripts)
    travellers:                     # ab 16 Spielern: count = Spieler − 15
      count: 0
      pool: []                      # empfohlene Traveller, mind. count Stück
      evil_max: 0                   # Richtwert ≈ ein Drittel
      notes: ""
    bluffs:
      recommended: [washerwoman, librarian, ravenkeeper]   # genau 3
      alternatives: [soldier]       # optional
      notes: Warum diese Bluffs …
    rationale: |
      Warum diese Rollen, welche Spannungen, was erwartet die Gruppe.
    storyteller_notes:
      first_night: [...]            # nur was in Nacht 1 wirklich passiert
      watch_out: [...]              # Interaktionen, Fallstricke
      tips: [...]
    acknowledged_lints:             # jede ausgelöste Warnung mit Begründung
      - id: tb-early-end-beginner
        reason: …
    sources: [https://…]
    metrics: {balance_z: 1.14, complexity_pct: 30}   # generiert durch `botc fmt`
```
