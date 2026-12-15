# Balance-Kritik – Abwechslung im Block Trouble Brewing 06–10

Grundlage: `setups/trouble-brewing/06-spieler.yaml` bis `10-spieler.yaml` (Branch `setups/trouble-brewing/06-10`, Commit 2f7b9a5), 15 Varianten. Die Kritik je Variante steht in `<NN>-spieler.md` unter „Balance-Kritik“.

## Häufigkeit der Rollen (ohne Imp, 15 Varianten)

| Rolle | Anzahl | Bemerkung |
|---|---|---|
| Empath | **10** | in allen 5 Einsteigervarianten und in 5 weiteren |
| Undertaker | 8 | |
| Poisoner, Fortune Teller, Chef | je 7 | |
| Washerwoman, Investigator | je 6 | |
| Monk, Scarlet Woman | je 5 | **genau** die 5 Einsteigervarianten |
| Mayor | 5 | **genau** die 5 Experten-Varianten |
| Spy | 5 | |
| Virgin, Recluse, Librarian, Ravenkeeper, Slayer, Drunk | je 4 | |
| Butler, Saint, Soldier | je 3 | |
| Baron | 1 | |

## Befund
1. **Feste Schablone je Schwierigkeitsgrad.** Jede Einsteigervariante = Empath + Monk + Scarlet Woman (+ meist Chef/FT). Jede Experten-Variante = Mayor (+ meist Slayer). Wer mit wechselnder Gruppengröße spielt, erkennt am Schwierigkeitsgrad schon den halben Beutel. Das widerspricht dem Projektziel aus `knowledge/allgemein.md` („nicht immer dieselben fünf Rollen“).
2. **Einsteiger 07/09/10 fast identisch:** Chef + Empath + FT + Monk + SW in allen dreien, 10 enthält 07 vollständig.
3. **Saint + Poisoner** in 06, 08, 09. **Saint + Slayer + Poisoner + Chef** in 08 und 09 (benachbarte Spielerzahlen).
4. **Minion-Muster:** SW nur in Einsteigervarianten. Daneben pro Spielerzahl fast immer „eine Poisoner-, eine Spy-Variante“. Bei 7 gibt es zwei Poisoner-Varianten mit gleicher Struktur (0 Outsider, Investigator + Undertaker in beiden). Der Baron kommt nur einmal vor, obwohl `knowledge/trouble-brewing.md` ihn ausdrücklich für 10 empfiehlt (dort erfüllt).
5. **Ursache Mayor:** Die Komplexität hängt fast nur an Mayor/Recluse/Spy/Poisoner (je 2). Ohne Mayor fällt z. B. 08-experte von P81 auf P42 und wäre für „experte“ unzulässig. Der Mayor in jedem Experten-Beutel ist also ein Artefakt der Gewichte, keine Designentscheidung.
6. **Positiv:** Innerhalb jeder Datei unterscheiden sich die Varianten im Spielgefühl deutlich, und 07-giftige-faehrten (ohne Empath/FT) ist ein gutes Beispiel für Abwechslung.

## Vorgeschlagene Tausche für mehr Abwechslung (z an Kopien geprüft)

| Variante | Tausch | z vorher → nachher | Wirkung |
|---|---|---|---|
| tb-07-einsteiger | Empath → Undertaker | +1,07 → +0,71 | Einsteigervariante ohne Empath |
| tb-08-einsteiger | Empath → Chef | +1,14 → +0,78 | dito, Butler bleibt Schwachpunkt |
| tb-10-einsteiger | Librarian → Investigator, Empath → Virgin | +1,12 → +0,84 | löst 10 von 07/09 |
| tb-08-heilig-und-vergiftet | Slayer → Virgin | +0,07 → +0,07 | trennt 08 von 09 |
| tb-06-heiliger-giftmischer | Saint → Recluse | +0,20 → +0,56 (P88, `P-COMPLEXITY` quittieren) | weniger Saint, regelkonform zu eigener Wissensbasis |
| tb-09-spion | Butler → Drunk (`drunk_as: fortuneteller`) | +1,27 → +0,71 | Quittierung entfällt, Spy + Recluse + Drunk |
| tb-10-baron-und-spion | Ravenkeeper → Librarian | −0,75 → −0,61 | Baron/Saint-Bluff prüfbar |
| tb-10-showdown | Soldier → Undertaker, Ravenkeeper → Virgin | +0,69 → +0,84 | zweite laufende Info, keine toten Rollen gegen Spy |

Mit diesen Tauschen fiele der Empath von 10 auf 7 Vorkommen. Der Mayor bleibt in allen Experten-Varianten. Das lässt sich ohne Anpassung der Komplexitätsgewichte bzw. der Profilgrenze (siehe Feedback in 08) nicht sinnvoll ändern.

## Empfehlung an die Heuristik / Pipeline
- Eine Abwechslungsprüfung über benachbarte Spielerzahlen einführen (analog zu `min_variant_distance`, aber dateiübergreifend, z. B. Rollen-Jaccard ≥ 0,4 zur gleichen Schwierigkeit bei N±1).
- Komplexitätsprofil „experte“ prüfen (s. Punkt 5).
