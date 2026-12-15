# Balance-Heuristik – was die Zahlen bedeuten (und was nicht)

## Berechnung (`tools/botc/balance.py`)
- **Gut-Wert** = Summe aus `info + protection + utility − risk` aller guten Rollen im Spiel
  (der Drunk zählt nichts, seine Scheinrolle ist nicht im Spiel).
- **Böse-Wert** = Summe `power` der bösen Rollen + Summe `misinfo` aller Rollen im Spiel.
- **Rohwert** = Gut − Böse + Verschiebungen (`shift`) der zutreffenden Lints.
- **Balance-Index (z)**: Rohwert verglichen mit 4.000 zufälligen, regelkonformen Beuteln derselben
  Spielerzahl (`calibration.json`, fester Seed). 0 = durchschnittlicher legaler Beutel,
  positiv = eher gut-lastig, negativ = eher böse-lastig.
- **Komplexität**: Summe `complexity`, als Perzentil der Zufallsbeutel.

## Eichung
- Die TPI-Einsteigerbeutel für Trouble Brewing landen bei z ≈ +1,1 und niedriger Komplexität. Daher
  dürfen Einsteiger-Varianten leicht gut-lastig sein (Profil −0,75 … +1,5).
- Das BMR-Almanach-Setup für Erst-Storyteller landet deutlich im Negativen (≈ −2,0) – passend dazu,
  dass BMR insgesamt leicht böse-lastig gilt; die Heuristik bewertet Tinker/Moonchild aber vermutlich
  zu streng. Offener Punkt für spätere Eichung (z. B. mit Daten aus echten Runden).
- Diese Anker sind in `tests/test_calibration.py` festgehalten. Wer Gewichte ändert, muss sie erfüllen.

## Grenzen
- Interaktionen (Synergien, Konter) werden nur über die Lints grob erfasst.
- Sitzordnung, Storyteller-Stil und Spielerfahrung dominieren die echte Balance – laut TPI stärker als
  die Beutelwahl. Die Zahl ist daher eine **Review-Hilfe**: Auffällige Werte erfordern eine Begründung,
  sie entscheiden nichts allein.
- Besseres Feedback liefern echte Runden: Ergebnisse gern als Issue erfassen (Sieger, Tage, Eindruck).

## Änderungen
- Praxistest 1: Drunk-Störwert = 1 + (Wert der Scheinrolle)/2; neue Spy-Lints; siehe `knowledge/praxistests.md`.
