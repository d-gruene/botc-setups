# Prüfbericht Trouble Brewing – 7 Spieler

## Balance-Kritik

Kennzahlen (`python3 -m botc score`, Branch `setups/trouble-brewing/06-10`): Einsteiger z=+1,07 / P12, Giftige Fährten z=−0,00 / P51, Der letzte Schuss z=+0,35 / P89. `validate`: 0 Fehler, 0 Warnungen.

Rahmen bei 7 Spielern: 0 Outsider, 1 Minion, drei Hinrichtungen bis zum Finale (7 → 6 → 5 → 4 → 3). Die Scarlet Woman greift an Tag 1 und Tag 2.

### tb-07-einsteiger – Viel Licht, ein Schatten – **OK MIT ANMERKUNGEN**
- **Gut optimal:** Chef (0 oder 1 bei zwei Bösen), Empath und Fortune Teller sind ohne Gift alle wahr. Bis Tag 2 hat Gut zwei Empath-Zahlen und zwei FT-Prüfungen. Das reicht in der Regel, um den Imp an Tag 2 oder 3 zu finden.
- **Böse optimal:** Imp blufft Soldier oder Ravenkeeper, die SW claimt Washerwoman. Ziel ist, dass der Imp früh (Tag 1/2, ≥5 Lebende) stirbt und die SW übernimmt, oder Starpass auf die SW. Mehr Werkzeug hat Böse nicht.
- **Librarian tut fast nichts.** Bei 0 Outsidern lernt er „0“, und das weiß jeder, der die Verteilung kennt. Der einzige Nutzen ist, dass Outsider-Claims als Lüge erkennbar werden. Für Einsteiger ist das eher eine tote Rolle als ein „Anker“.
- Gut-lastig, aber im Einsteigerprofil und gewollt. Der Abstand zur Einsteigervariante 09 und 10 ist allerdings klein (Chef + Empath + FT + Monk + SW in allen dreien, siehe `block-06-10.md`).
- **Tauschvorschlag (Abwechslung):** **Empath → Undertaker**, Bluff-Alternative `undertaker` durch `empath` ersetzen: z=+0,71, P12, im Profil. Damit gibt es eine Einsteigervariante ohne Empath, und der Undertaker zeigt Neulingen nach jeder Hinrichtung, ob sie richtig lagen. Alternativ **Librarian → Undertaker** (z unverändert +1,07), wenn Empath bleiben soll.

### tb-07-giftige-faehrten – Giftige Fährten – **OK**
- **Gut optimal:** Der Investigator zeigt unvergiftet zwangsläufig den Poisoner und einen Unschuldigen (Nacht 1: ~4/5, weil der Poisoner blind vergiftet). Washerwoman bestätigt einen Townsfolk. Der Undertaker prüft jede Hinrichtung. Gut kann den Poisoner hinrichten und hat dann zwei Hinrichtungen für den Imp mit wahrer Info.
- **Böse optimal:** Imp claimt Librarian „0“ (ist wahr, also unangreifbar) oder Chef. Ab Nacht 2 vergiftet der Poisoner den mutmaßlichen Undertaker, der Imp tötet ungeoutete Spieler und riskiert dabei Soldier/Ravenkeeper. Böse muss Gut dazu bringen, einen Unschuldigen aus dem Investigator-Paar hinzurichten.
- Beide Seiten haben echte Entscheidungen, keine Rolle ist tot. Der Soldier ist als Kill-Schwamm hier sinnvoll, weil Böse ihn nicht kennt.
- Einzige Variante im Block ganz ohne Empath und Fortune Teller. Das ist gut so.
- Die Zahl (z≈0) halte ich für plausibel.

### tb-07-letzter-schuss – Der letzte Schuss – **OK MIT ANMERKUNGEN** (eher gut-lastiger als +0,35)
- **Gut optimal:** Investigator zeigt (meist) den Poisoner, der FT sucht den Imp, der Slayer schießt auf ein FT-„Ja“. Undertaker bestätigt. Ohne Scarlet Woman beendet ein Treffer sofort das Spiel. Gut hat drei Hinrichtungen **plus** einen Schuss **plus** den Mayor-Ausweg im Finale.
- **Böse optimal:** Der Poisoner muss in Nacht 1 blind raten und danach zwischen Slayer und FT wählen. Er kann nicht beide abdecken. Der Imp tötet den FT in Nacht 2, der Mayor lenkt Kills ggf. um. Böse hat weder Sicherheitsnetz noch zweiten Minion.
- **Nicht „experte“ im Sinne des Projekts:** `allgemein.md` beschreibt Experte als „viel Fehlinformation“. Hier gibt es genau einen Poisoner gegen fünf starke Townsfolk. Das Experten-Gefühl kommt nur aus der Komplexität (Mayor zählt 2). Ich sehe Gut realistisch bei +0,75 bis +1, nicht bei +0,35.
- Gleiche Struktur wie „Giftige Fährten“ (Poisoner + Imp, 0 Outsider, Investigator und Undertaker in beiden). Die zwei Nicht-Einsteiger-Varianten bei 7 unterscheiden sich weniger, als die Titel versprechen.
- **Tauschvorschlag:** **Investigator → Soldier**, Bluff-Alternative `soldier` durch `investigator` ersetzen: z=+0,35 (unverändert), P89. Damit fällt der fast sichere Poisoner-Fund in Nacht 1 weg, Gut muss über FT + Slayer gehen, und der Imp muss raten, wen er angreifen kann. Die Heuristik merkt den Unterschied nicht (siehe Feedback).
- Nicht empfohlen: Poisoner → Spy (z=+0,89, Hinweis `tb-spy-no-misdirect`). Das würde die Variante noch gut-lastiger machen.

### Feedback zur Heuristik
1. **Investigator bei genau einem Minion:** Ohne Baron/Recluse/Spy zeigt der Investigator fast zwangsläufig den einzigen Minion. Das ist deutlich mehr wert als `info 2` (gleich viel wie Soldier `1+1`). Vorschlag: Lint `tb-investigator-single-minion` (count Minions = 1, none recluse/spy, shift +0,5).
2. **Librarian bei 0 Outsidern** ist fast wertlos. Vorschlag: Lint mit `outsiders_max: 0`, `all: [librarian]`, shift −1,0.

## Regelprüfung

Geprüft am 2026-12-15 durch `regel-pruefer`, Stand Commit 2f7b9a5. Quellen: offizielles Wiki, Seiten Imp, Scarlet_Woman, Librarian, Poisoner, Ravenkeeper, Soldier, Slayer, Mayor, Investigator, Undertaker, Monk, Empath, Chef, Fortune_Teller, Washerwoman. Nacht 1 mit `nightorder` abgeglichen.

`validate -v`: 0 Fehler, 0 Warnungen, 0 Hinweise.

Basisverteilung für 7 Spieler: 5 Townsfolk / 0 Outsider / 1 Minion / 1 Demon. Kein Modifikator, 0 Traveller. Minion-/Dämon-Info und drei Bluffs gelten ab 7 Spielern, das ist korrekt eingetragen.

### tb-07-einsteiger – Viel Licht, ein Schatten

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5/0/1/1 (librarian, chef, empath, fortuneteller, monk / – / scarletwoman / imp): korrekt | player-counts.yaml |
| Bluffs washerwoman, ravenkeeper, soldier (+ undertaker) | nicht im Spiel, gut: korrekt | – |
| rationale: Librarian lernt „0“; ohne Gift/Drunk/Spy/Recluse sind alle Infos wahr | korrekt | Wiki Librarian („Or that zero are in play.“) |
| first_night: Minion-/Dämon-Info → Librarian → Chef → Empath → FT | korrekt, entspricht `nightorder` | – |
| watch_out SW „unmittelbar vor dem Tod … mindestens fünf“ | korrekt | Wiki Scarlet Woman |
| watch_out „Tötet sich der Imp selbst **und leben mindestens fünf Spieler**, wird die Scarlet Woman zum Imp.“ | **FEHLER** (bekannte Fehlerklasse, steht in regeldetails.md): Der Starpass hat keine Spielerzahl-Bedingung. Die SW ist der einzige Minion und wird auch bei 4 oder weniger Lebenden zum Imp, sofern sie lebt. | Wiki Imp („If you kill yourself this way, a Minion becomes the Imp.“, „choose an alive Minion“, keine Spielerzahl-Bedingung) |
| tips | keine Regelfehler | – |
| acknowledged_lints `[]` | korrekt | validate |

**Urteil: DURCHGEFALLEN.** Korrektur: „Tötet sich der Imp selbst, wird die Scarlet Woman (einziger Minion) zum Imp – unabhängig von der Zahl der Lebenden, sofern sie lebt; sie sofort wecken und informieren.“

### tb-07-giftige-faehrten – Giftige Fährten

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5/0/1/1 (washerwoman, investigator, undertaker, ravenkeeper, soldier / – / poisoner / imp): korrekt | player-counts.yaml |
| Bluffs librarian, chef, monk (+ empath) | nicht im Spiel: korrekt; Librarian-„0“ ist hier wahr | Wiki Librarian |
| first_night: Minion-/Dämon-Info → Poisoner → Washerwoman → Investigator | korrekt | nightorder |
| watch_out Poisoner zuerst, Gift bis zur nächsten Abenddämmerung | korrekt | Wiki Poisoner („tonight and tomorrow day“, „Each dusk … becomes healthy“) |
| watch_out „Ein vergifteter Ravenkeeper bekommt beim Tod eine **beliebige (falsche)** Rolle.“ | Anmerkung: Der Storyteller **darf** falsche Info geben, muss aber nicht. | allgemeine Gift-Regel; Wiki Ravenkeeper |
| watch_out Soldier nur vor dem Dämon sicher, vergiftet tötbar | korrekt | Wiki Soldier |
| watch_out Undertaker nur nach Hinrichtung | korrekt | Wiki Undertaker |
| tips Investigator zeigt unvergiftet den Poisoner | korrekt | Wiki Investigator |
| acknowledged_lints `[]` | korrekt | validate |

**Urteil: BESTANDEN MIT ANMERKUNGEN.** „eine beliebige (falsche) Rolle“ → „darf eine falsche Rolle erfahren“.

### tb-07-letzter-schuss – Der letzte Schuss

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5/0/1/1 (investigator, fortuneteller, undertaker, slayer, mayor / – / poisoner / imp): korrekt | player-counts.yaml |
| Bluffs washerwoman, monk, ravenkeeper (+ soldier) | nicht im Spiel: korrekt | – |
| rationale: ohne SW beendet jeder Treffer auf den Imp das Spiel | korrekt | Wiki Slayer („The Imp dies, and good wins!“) |
| first_night: Minion-/Dämon-Info → Poisoner → Investigator → FT | korrekt | nightorder |
| watch_out vergifteter Slayer verbraucht die Fähigkeit | korrekt | Wiki Slayer |
| watch_out Mayor-Umleitung und Mayor-Sieg | korrekt | Wiki Mayor |
| watch_out „Tötet sich der Imp selbst, wird der Poisoner zum Imp.“ | Anmerkung: nur, wenn der Poisoner lebt | Wiki Imp („choose an alive Minion“) |
| tips Slayer-Bluff: „passiert einfach nichts“ | korrekt | Wiki Slayer |
| acknowledged_lints `[]` | korrekt | validate |

**Urteil: BESTANDEN MIT ANMERKUNGEN.** „…wird der Poisoner zum Imp, sofern er lebt.“

## Regelprüfung (Runde 2)

Geprüft am 2026-12-15 durch `regel-pruefer`, Stand Commit d3ea0be. Quellen: offizielles Wiki, Seiten Imp, Undertaker, Ravenkeeper, Poisoner, Empath.

`validate -v`: 0 Fehler, 0 Warnungen, 0 Hinweise. Verteilung je Variante 5/0/1/1, kein Modifikator, 0 Traveller. Nacht 1 entspricht `nightorder`.

### tb-07-einsteiger – Viel Licht, ein Schatten (Empath → Undertaker)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5/0/1/1 (librarian, chef, fortuneteller, undertaker, monk / – / scarletwoman / imp): korrekt | player-counts.yaml |
| Korrektur Runde 1 (Starpass) | umgesetzt: „unabhängig von der Zahl der Lebenden, sofern sie lebt“ | Wiki Imp |
| Bluffs washerwoman, ravenkeeper, soldier (+ empath) | nicht im Spiel, gut: korrekt | – |
| rationale: Undertaker bestätigt Hinrichtungen; ohne Gift/Drunk alle Infos wahr | korrekt (kein Spy/Recluse im Spiel) | Wiki Undertaker |
| first_night ohne Undertaker; watch_out Undertaker nur nach Hinrichtung | korrekt | Wiki Undertaker („Each night except the first“) |

**Urteil: BESTANDEN.**

### tb-07-giftige-faehrten – Giftige Fährten

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Korrektur Runde 1 (Ravenkeeper vergiftet) | umgesetzt: „darf … eine falsche Rolle erfahren“ | Wiki Ravenkeeper, Poisoner |

**Urteil: BESTANDEN.**

### tb-07-letzter-schuss – Der letzte Schuss

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Korrektur Runde 1 (Starpass) | umgesetzt: „…wird der Poisoner zum Imp, sofern er lebt“ | Wiki Imp |

**Urteil: BESTANDEN.**
