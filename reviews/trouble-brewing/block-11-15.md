# Prüfbericht Trouble Brewing – Block 11–15: Abwechslung

Balance-Kritiker, 2026-12-15. Grundlage: `python -m botc score`, `variant_distance` (Jaccard der Rollen im Spiel,
ohne `drunk_as`). Vergleich: Zwei Zufallsbeutel haben bei 11 Spielern im Mittel Distanz 0,64, bei 14 Spielern 0,51
(10-%-Quantil 0,35). Werte unter 0,35 sind also auffällig, auch wenn bei 13–15 neun von 13 Townsfolk im Spiel sind.

## Befund

| Paar | Distanz | Gemeinsam |
|---|---|---|
| 11-barons-gefolge – 14-drei-gesichter | **0,21** | Baron+Spy, Recluse+Butler+Drunk, Investigator/Empath/FT/Soldier/Mayor |
| 14-einsteiger – 15-einsteiger | 0,29 | Poisoner+Spy+SW, 7 gleiche Townsfolk |
| 14-schuss-im-nebel – 15-wachsame-stadt | 0,29 | P+Spy+SW, Drunk, Slayer/RK/Monk/Undertaker, keine laufende Info |
| 14-drei-gesichter – 15-baron-gala | 0,29 | Baron+SW, Butler/Recluse/Drunk, Chef/Empath/FT/Mayor |
| 13-barons-ball – 14-drei-gesichter | 0,31 | identische Minions Baron+Spy+SW, Butler+Recluse |
| 12-schattenspiel – 15-wachsame-stadt | 0,31 | P+Spy, Drunk+Recluse, Slayer/Virgin/RK/Monk/UT |

**Minion-Kombinationen bei 13–15** (vier mögliche): Poisoner+Spy+SW 5× (13-E, 14-E, 14-X, 15-E, 15-F),
Baron+Spy+SW 2×, Baron+Poisoner+SW 2×, **Baron+Poisoner+Spy 0×**. In 14 und 15 haben je zwei Varianten exakt dasselbe
böse Team.

**Outsider/Drunk:** Drunk in 13 von 15 Varianten, Drunk+Poisoner in 11 von 15. Drunk-Scheinrolle: Fortune Teller 3×
(11-F, 12-X, 14-X), Monk 2× (11-E, 12-E), Slayer 2× (11-X, 12-F), Investigator 2× – beide in Datei 15. Saint nur 2×.

**Wiederkehrende Muster:**
- „Keine laufende Info, Poisoner+Spy, Drunk-FT/-Investigator, Slayer + Ravenkeeper + Monk“ – 12-X, 14-X, 15-F.
- „Baron+Spy, Recluse+Butler, Empath+FT+Soldier+Mayor“ – 11-X, 13-F, 14-F.
- Einsteiger 12 und 14 ohne Empath.

## Bewertung

- Bei 13–15 ist die Ähnlichkeit der Townsfolk unvermeidbar; dort müssen Minions und Outsider den Unterschied
  schaffen. Das gelingt teilweise: Die Einsteiger-Spalte steigert die Outsider (0 → Drunk → Butler+Drunk), die Baron-Spalte
  ebenfalls (2 → 3 → 4, Saint erst bei 15). **Nicht** gelungen: Die Minion-Wahl ist einseitig (P+Spy+SW in 5 von 9),
  und die Baron-Varianten 13/14 verwenden dieselben Minions und Outsider.
- Bei 11–12 (mehr Spielraum) wird er nicht genutzt: 11-E und 11-F teilen das gesamte böse Team, 11-X ist der
  Vorlagebeutel für 14-F.

## Empfohlene Änderungen (durchgerechnet an einer Kopie des Blocks in /tmp, keine E-SIMILAR, alle im Profil)

| Variante | Tausch | z neu | P neu |
|---|---|---|---|
| tb-14-drei-gesichter | SW → Poisoner, Mayor → Undertaker, Schwierigkeit → experte | −0,87 | 62 |
| tb-14-schuss-im-nebel | Soldier → Empath, Schwierigkeit → fortgeschritten | +0,07 | 62 |
| tb-15-wachsame-stadt | Washerwoman → Empath | +0,41 | 53 |
| tb-12-einsteiger | Soldier → Empath, `drunk_as: chef` | +0,64 | 42 |
| tb-13-einsteiger | Librarian → Monk | +0,34 | 31 |
| tb-11-buergermeisterwahl (optional) | Poisoner → Spy | +0,64 | 52 |

Nach diesen Änderungen: niedrigste Distanz im Block 0,29 (statt 0,21), Baron+Poisoner+Spy einmal vertreten, jede
Fortgeschritten-/Experten-Variante mit mindestens einer Empath-/FT-Rolle oder bewusst als Experte markiert.
Nicht kombinieren: Empath-Tausch in 12-einsteiger **und** 12-schattenspiel (E-SIMILAR 0,29).
Bluffs, Nachtreihenfolge (`botc nightorder`) und Begleittexte müssen nach jedem Tausch neu erzeugt werden.
