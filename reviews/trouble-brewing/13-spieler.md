# Prüfbericht Trouble Brewing – 13 Spieler

## Regelprüfung

Prüfer: regel-pruefer · Validator: `0 Fehler`, Hints `tb-spy-ravenkeeper` (V1), `tb-drunk-poisoner` (V3) · Basis 13 Spieler: 9 TF / 0 O / 3 M / 1 D.

### tb-13-einsteiger – BESTANDEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 9/0/3/1 = 13; „Neun Townsfolk“, „Drei Minions“ stimmen | [Setup](https://wiki.bloodontheclocktower.com/Setup) |
| Bluffs | Monk, Fortune Teller, Mayor – nicht im Spiel | – |
| Librarian bei 0 Outsidern, Spy als Outsider | korrekt | [Spy](https://wiki.bloodontheclocktower.com/Spy) |
| Nacht 1 | Poisoner → Washerwoman → Librarian → Investigator → Chef → Empath → Spy ✓ | regeldetails.md |
| Virgin + Spy, Starpass | korrekt | [Scarlet Woman](https://wiki.bloodontheclocktower.com/Scarlet_Woman) |

### tb-13-barons-ball – BESTANDEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Baron: 9→7 TF, 0→2 O → 7/2/3/1 = 13 ✓ | [Baron](https://wiki.bloodontheclocktower.com/Baron) |
| Bluffs | Washerwoman, Undertaker, Saint (+Ravenkeeper) | – |
| Nacht 1 | Chef → Empath → Fortune Teller → Butler → Spy ✓ | regeldetails.md |
| Recluse für Empath/FT/Chef/Slayer; Slayer-Schuss auf Recluse kann töten | korrekt | [Recluse](https://wiki.bloodontheclocktower.com/Recluse), [Slayer](https://wiki.bloodontheclocktower.com/Slayer) |
| Mayor, Butler, Starpass | korrekt | – |

### tb-13-gift-und-gefolge – BESTANDEN MIT ANMERKUNGEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Baron → 7/2/3/1 = 13 ✓ | Baron |
| Drunk-Scheinrolle | Chef, nicht im Spiel, nicht als Bluff | [Drunk](https://wiki.bloodontheclocktower.com/Drunk) |
| Nacht 1 | Poisoner → Washerwoman → Drunk(Chef) → Empath → Fortune Teller ✓ | regeldetails.md |
| bluffs.notes | „…der Imp einen davon (oder den Recluse) benennen kann“ – der Recluse ist selbst einer der Outsider; außerdem kennt der Imp die Outsider nicht, er kann nur raten. | Recluse |

Korrektur (empfohlen): „Librarian passt, weil mit dem Baron Outsider zu erwarten sind; der Imp muss aber raten, wer sie sind.“

## Balance-Kritik

Werkzeug: `python -m botc score` (Kalibrierung 13 Spieler: Mittel +4,40, SD 3,26 – hoch, weil 0 Basis-Outsider). Tauschvorschläge an Kopien in `/tmp` durchgerechnet.

### tb-13-einsteiger (z +0,34, P31) – OK MIT ANMERKUNGEN
- **Böse optimal:** Spy macht dem Imp einen Fortune-Teller-Bluff stimmig (gefährlich für Gut), Poisoner sitzt auf dem Empath, Imp meidet den Ravenkeeper (Spy kennt ihn). Scarlet Woman fängt den ersten Imp-Tod auf.
- **Gut optimal:** Sechs Nacht-1-Infos (Washerwoman, Librarian, Investigator, Chef, Empath + Spy-Registrierung als Störung). Bei vier Bösen unter 13 sind Chef und Empath sehr aussagekräftig; Virgin und Soldier sichern ab.
- Der Librarian ist bei 0 Outsidern fast wirkungslos (lernt „0“, bestätigt höchstens, dass niemand Drunk ist). Für Einsteiger ist eine nächtlich aktive Rolle wertvoller.
- Spy ist für einen Einsteiger-Minion schwer zu spielen – bei 13 Spielern ohne Baron aber unvermeidbar (einzige baronfreie Minion-Kombination ist Poisoner+Spy+SW). Im Storyteller-Text darauf hinweisen.
- **Tausch:** Librarian → Monk ergibt z **+0,34** (unverändert), P31. Monk ist derzeit Bluff → Librarian als Bluff übernehmen (bei 0 Outsidern ein bequemer Bluff für den Imp, aber das ist Lernstoff).

### tb-13-barons-ball (z −0,43, P72) – OK MIT ANMERKUNGEN
- **Böse optimal:** Spy liest, Imp tötet Empath/FT (Monk schützt evtl.), Imp blufft Saint oder Undertaker mit Spy-Hilfe. Recluse-Registrierung auf FT/Empath/Chef.
- **Gut optimal:** Ohne Poisoner und ohne Drunk sind Chef, Empath und Fortune Teller verlässlich bis auf Spy/Recluse. Dazu Slayer, Soldier, Mayor. Ich halte die Variante eher für **gut-lastig** als für leicht böse – TPI: Spy+Butler ist für Gut leichter als Drunk+Poisoner.
- Gutes „fortgeschritten“-Gefühl. Problem ist die Wiederholung mit 14 (gleiche Minions Baron+Spy+SW, Butler+Recluse, fünf gleiche Townsfolk; Distanz 0,31) – Behebung bei 14 vorgeschlagen.

### tb-13-gift-und-gefolge (z −1,35, P72) – OK
- **Böse optimal:** Poisoner auf Empath/FT, Drunk-Chef liefert eine falsche Zahl, Recluse verfälscht; Imp blufft Librarian und benennt Recluse/Drunk als Outsider. Scarlet Woman als Rückversicherung.
- **Gut optimal:** Empath, Fortune Teller und Undertaker laufen; Monk, Virgin, Mayor. Gut muss Widersprüche zwischen drei laufenden Infos auflösen – fordernd, aber machbar.
- Härteste Variante des Blocks laut Zahl, in meiner Einschätzung aber eher ausgeglichen: Der Baron-Platz hat keine laufende Wirkung, und Gut behält drei laufende Infos. Für „experte“ passend.

### Feedback zur Heuristik
- Bei 13 Spielern (0 Basis-Outsider) kostet ein Baron zwei Townsfolk-Werte – die Zahl fällt dadurch um ≈1,3 z. 13-barons-ball und 13-gift-und-gefolge erscheinen dadurch böser, als ich sie einschätze. Stützt den offenen Punkt aus Praxistest 2 (Baron-Beutel ~2 z zu böse?).
- Die fehlende Poisoner-/Drunk-Störung (13-barons-ball) hat keinen eigenen Lint; ein Hint „kein Poisoner und kein Drunk“ mit Verschiebung +0,5 wäre analog zu `tb-spy-no-misdirect`.

## Regelprüfung (Runde 2)

Prüfer: regel-pruefer · Basis: `git show HEAD -- setups/` (5cb0c00) · Validator `python3 -m botc validate ../setups/trouble-brewing -v`: 0 Fehler, 0 Warnungen, nur Hints.

### tb-13-einsteiger – unverändert (nur Metriken) – BESTANDEN

### tb-13-ratssitzung (neu, ersetzt tb-13-barons-ball) – DURCHGEFALLEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 9 TF / 0 O / 3 M / 1 D = 13, kein Modifikator; „Neun Townsfolk ohne Outsider“ stimmt | [Setup](https://wiki.bloodontheclocktower.com/Setup) |
| Bluffs | Investigator, Chef, Ravenkeeper (+Empath) – gut, nicht im Spiel; Spy-gestützter Empath-Bluff plausibel | [Spy](https://wiki.bloodontheclocktower.com/Spy) |
| Nacht 1 | Poisoner → Washerwoman → Librarian → Fortune Teller → Spy ✓ (Monk, Undertaker nicht in Nacht 1) | regeldetails.md |
| Librarian bei 0 Outsidern | korrekt (0, außer vergiftet oder Spy registriert als Outsider) | [Librarian](https://wiki.bloodontheclocktower.com/Librarian) |
| Slayer, Mayor, Starpass/Scarlet Woman | korrekt | [Slayer](https://wiki.bloodontheclocktower.com/Slayer), [Mayor](https://wiki.bloodontheclocktower.com/Mayor), [Imp](https://wiki.bloodontheclocktower.com/Imp) |
| Zählung „Slayer, Virgin, Soldier, Monk und Mayor“ | alle fünf im Spiel ✓ | – |
| watch_out Virgin | **Fehler:** „Die Virgin reagiert nur auf die erste Nominierung durch einen Townsfolk“ – liest sich, als verbrauche eine Nominierung durch einen Nicht-Townsfolk die Fähigkeit nicht. Laut Wiki verliert die Virgin ihre Fähigkeit nach der **ersten** Nominierung, egal wer nominiert. | [Virgin](https://wiki.bloodontheclocktower.com/Virgin) |

Korrektur: „Die Virgin reagiert nur auf die erste Nominierung und nur, wenn ein Townsfolk sie nominiert; der Spy darf dabei als Townsfolk registrieren.“ (Formulierung wie in TB 14/15.)

Nachtrag: Im Arbeitsbaum liegt (noch nicht committet, nicht von mir) bereits eine Änderung aller Virgin-Hinweise in TB 11–15 auf „Die erste Nominierung verbraucht die Virgin-Fähigkeit; ist der Nominierende ein Townsfolk (der Spy darf so registrieren), wird er sofort hingerichtet.“ Diese Formulierung ist korrekt ([Virgin](https://wiki.bloodontheclocktower.com/Virgin)); mit ihrem Commit ist der Befund behoben und das Urteil BESTANDEN.

### tb-13-gift-und-gefolge – BESTANDEN
| Befund Runde 1 | Ergebnis | Beleg |
|---|---|---|
| bluffs.notes „Imp kann … (oder den Recluse) benennen“ | behoben: „der Imp kennt sie nicht, kann aber eine plausible Paarung raten“ | [Recluse](https://wiki.bloodontheclocktower.com/Recluse) |

### Vorschlag für regeldetails.md
- **Virgin:** Die erste Nominierung verbraucht die Fähigkeit immer – auch wenn der Nominierende kein Townsfolk ist oder die Virgin vergiftet/betrunken ist. Nicht „erste Nominierung durch einen Townsfolk“ schreiben. [Virgin](https://wiki.bloodontheclocktower.com/Virgin)
