# Praxistests der Pipeline

## Praxistest 1 – Trouble Brewing, 9 Spieler (2026-12-15)

**Ablauf:** Designer (Claude) entwirft 3 Varianten mit Hilfe von `botc candidates`, Engine prüft,
dann zwei unabhängige Agenten (`regel-pruefer`, `balance-kritiker`) nur mit dem Dateipfad.

**Ergebnis Engine:** Struktur, Verteilung, Drunk-Scheinrolle, Bluffs – fehlerfrei. Sie fand eine leicht
gut-lastige Variante (Spy-Variante mit Butler), die daraufhin angepasst wurde.

**Ergebnis Regelprüfer:** alle drei Varianten DURCHGEFALLEN – wegen der **Begleittexte**, nicht der
Rollenwahl. Neun Fehler, u. a.:
- Mayor-Regel falsch (zwei Tote statt Ersatztod)
- Virgin/Spy-Logik verdreht
- Reihenfolge der ersten Nacht falsch (Empath vor Chef)
- Recluse-Registrierung für die Washerwoman behauptet
- „Gift tötet den Soldier“, Undertaker „jede Nacht“

**Ergebnis Balance-Kritik:** Die Spy-Variante wäre durch die Heuristik als ausgeglichen durchgegangen,
ist aber böse-lastig: Der Spy entwertet Saint, Ravenkeeper und Virgin; ab Nacht 2 hat Gut keine
laufende Information.

**Konsequenzen (Branch `framework/praxistest-1`):**
1. Nachtreihenfolge als Daten (`night` je Rolle) + Prüfung `E-NIGHT1-*` + Gerüst `botc nightorder`.
2. Neue Lints `tb-spy-saint`, `tb-spy-ravenkeeper`, `tb-no-repeating-info`.
3. Drunk-Stärke hängt jetzt von seiner Scheinrolle ab.
4. `knowledge/regeldetails.md` mit geprüften Regelfakten; der Designer muss sie lesen.
5. Formatierung der Setup-Dateien lesbarer (Textlisten als Block).

**Lehre:** Die Rollenwahl lässt sich gut maschinell absichern, Freitext nicht. Deshalb bleibt die
unabhängige Regelprüfung Pflicht, und jede wiederkehrende Fehlerklasse wird möglichst in eine
maschinelle Prüfung überführt.

**Offen:** Saint-Risiko nach Informationsdichte skalieren; abnehmender Grenznutzen gleicher Rollentypen.

## Praxistest 2 – Trouble Brewing 11–15 (2026-12-15)

**Befund:** Für 14–15 Spieler fand die Kandidatensuche kaum Beutel im Profil. Ursache: Bei 13–15 Spielern
(drei von vier Minions) enthalten 75 % der zufälligen Beutel einen Baron; die Heuristik bewertet
Baron-Beutel rund 2 z-Punkte böser. Der Vergleichsmaßstab rutschte dadurch Richtung „böse“, und jeder
Beutel ohne Baron wirkte stark gut-lastig.

**Geprüfte Optionen:** Outsider-Grundwert (verkleinert die Lücke kaum, verschlechtert TPI-Eichung) und
Baron-Stärke (falsche Richtung) – beide verworfen.

**Änderung:** Beutel mit Setup-Modifikator gehen fest mit 25 % in den Maßstab ein (`MODIFIER_WEIGHT`).
Bei 9 Spielern unverändert, TPI-Anker unverändert; über alle Spielerzahlen konsistent (Test
`test_reference_is_consistent_across_player_counts`).

**Offen:** Ob ein Baron-Beutel wirklich ~2 z-Punkte böser ist, lässt sich nur mit Daten aus echten Runden
klären. Bis dahin: Baron-Beutel bewusst mit starken Townsfolk kombinieren.

**Prozessfehler (Praxistest 2):** Ein Branchwechsel im gemeinsamen Arbeitsverzeichnis, während ein Prüfagent
lief, entzog diesem die Dateien. Der Agent hat das korrekt erkannt und seine Berichte gesichert.
Konsequenz: Jeder Branch bekommt einen eigenen `git worktree`; Agenten arbeiten nur darin.

**Wiederkehrende Fehlerklassen in Begleittexten** (Regelprüfung TB 06–10): Starpass-Bedingung erfunden,
Spy-Wirkung auf den Fortune Teller behauptet, falsch gezählte Rollen, Spielertaktik in Storyteller-Hinweisen.
→ in `knowledge/regeldetails.md` aufgenommen. Zweimal vergaß der Designer `drunk_as`; die Engine fing beides ab.

## Praxistest 3 – Bad Moon Rising und Abschluss Trouble Brewing (2026-12-15)

- **Zentrale Textkorrekturen während laufender Prüfung:** Ein Prüfer bemerkte fremde, nicht committete
  Änderungen in seinen Dateien (Virgin-Satz). Inhaltlich richtig, aber derselbe Prozessfehler wie in
  Praxistest 2 – Änderungen an einem Worktree erst nach Abschluss der dort laufenden Prüfung.
- **Komplexitäts-Referenz** hatte dieselbe Baron-Verzerrung wie der Balance-Maßstab; ebenfalls auf 25 %
  Modifikator-Beutel gewichtet.
- **YAML-Anker** (`*id001`) entstanden bei geteilten Listen (Traveller-Pool); Formatierer schreibt sie nicht mehr.
- **Force-Push blockiert:** Ein bereits gepushter PR-Branch wurde lokal rebased; der Force-Push wurde
  (zu Recht) blockiert. Lösung: Framework per Merge hereinholen. Regel im Skill ergänzt.
- **Bluffs regelbasiert:** Für BMR 16–20 werden Bluffs aus einer festen Präferenzliste mit geprüften
  Kurzbegründungen gewählt – weniger Freitext, weniger Fehlerfläche.

## Praxistest 4 – Merge-Ablauf (2026-12-15)

Die Setup-PRs zielten auf `framework/praxistest-1` statt auf `main`. Nach dem Merge von PR #1 stellte GitHub ihr
Ziel nicht um (das passiert nur, wenn der Ziel-Branch gelöscht wird). PR #3–#7 landeten daher nur im
Framework-Branch, `main` bekam keinen Push, und der Pages-Workflow lief nicht. Korrektur: PR vom Framework-Branch
nach `main`; künftig zielen alle PRs direkt auf `main`.
