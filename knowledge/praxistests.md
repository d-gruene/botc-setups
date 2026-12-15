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
