# Prüfbericht Trouble Brewing – 20 Spieler

## Regelprüfung

Validator (`python3 -m botc validate ../setups/trouble-brewing -v`): 0 Fehler, 0 Warnungen, nur Hinweise. Kern 15 Charaktere + 5 Traveller = 20 ✓. Geprüft gegen Wiki: Travellers, Scapegoat, Gunslinger, Beggar, Bureaucrat, Thief, Virgin, Scarlet Woman.

### tb-20-einsteiger – **DURCHGEFALLEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung 15er-Kern | 9 TF / 2 OS / 3 MI / 1 DE = 15 ✓ (Basis 15: 9/2/3/1) | https://wiki.bloodontheclocktower.com/Setup |
| Traveller-Angaben | 5 Traveller = 20 − 15 ✓; Pool Scapegoat, Gunslinger, Beggar, Bureaucrat, Thief = offizielle TB-Empfehlung ✓; evil_max 1 bei 5·⅓ ≈ 1.67 (abgerundet – gerundet wäre es 2) – vertretbar, aber das Wiki meint „etwa ein Drittel der Fälle“ (Häufigkeit), keine Obergrenze. Rolle wählt der Spieler, Gesinnung der Storyteller ✓. | https://wiki.bloodontheclocktower.com/Travellers |
| Drunk | drunk_as soldier ✓ | https://wiki.bloodontheclocktower.com/Drunk |
| Virgin-Hinweis | FEHLER: „Die Virgin reagiert nur auf die erste Nominierung durch einen Townsfolk“ – falsch. Die Fähigkeit ist mit der **ersten** Nominierung verbraucht, egal wer nominiert; nur wenn dieser Nominierer Townsfolk ist (oder der Spy so registriert), wird er hingerichtet. Korrektur: „Die erste Nominierung verbraucht die Virgin-Fähigkeit; ist der Nominierer Townsfolk, wird er sofort hingerichtet.“ | https://wiki.bloodontheclocktower.com/Virgin |
| Scarlet Woman (rationale) | Anmerkung: „solange unmittelbar vorher mindestens fünf Spieler leben“ – gerade bei 5 Travellern „(Traveller zählen nicht)“ ergänzen. | https://wiki.bloodontheclocktower.com/Scarlet_Woman |
| Starpass / Scarlet Woman | OK, aber unvollständig: Bei 16–20 Spielern fehlt „(Traveller zählen nicht)“ bei der Fünf-Lebende-Grenze. Ergänzen, sonst zählt der Storyteller Traveller mit. | https://wiki.bloodontheclocktower.com/Scarlet_Woman |
| Bluffs | Librarian/Mayor/Saint ✓ | – |
| Exil-Hinweis | OK („Exil zählt nicht als Hinrichtung“). Empfehlung: Schwelle ergänzen – mindestens die Hälfte **aller** Spieler (auch Tote) muss zustimmen; jeder Traveller höchstens einmal pro Tag; Fähigkeiten wirken nicht auf Exile. | https://wiki.bloodontheclocktower.com/Travellers |
| Nacht 1 / Traveller | Anmerkung: Bureaucrat und Thief wachen **jede** Nacht (auch Nacht 1) auf; first_night nennt sie nicht. Hinweis ergänzen „gewählte Traveller (Bureaucrat/Thief) laut Nachtbogen wecken“. | https://wiki.bloodontheclocktower.com/Bureaucrat, https://wiki.bloodontheclocktower.com/Thief |
| Traveller-Hinweis Abstimmen | Anmerkung: „Gunslinger und Thief greifen stärker ins Abstimmen ein“ ist schief – Bureaucrat (3 Stimmen) und Beggar (Stimmmarker nötig) verändern das Abstimmen ebenso; der Gunslinger tötet einen Abstimmenden, statt Stimmen zu ändern. Das Wiki gibt keine Einsteigerempfehlung. | https://wiki.bloodontheclocktower.com/Gunslinger, https://wiki.bloodontheclocktower.com/Beggar |

**Korrektur:** Virgin-Satz korrigieren; Traveller-Zählhinweis in rationale und watch_out.

### tb-20-stadt-der-helden – **DURCHGEFALLEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung 15er-Kern | 9 TF / 2 OS / 3 MI / 1 DE = 15 ✓ (Basis 15: 9/2/3/1) | https://wiki.bloodontheclocktower.com/Setup |
| Traveller-Angaben | 5 Traveller = 20 − 15 ✓; Pool Scapegoat, Gunslinger, Beggar, Bureaucrat, Thief = offizielle TB-Empfehlung ✓; evil_max 1 bei 5·⅓ ≈ 1.67 (abgerundet – gerundet wäre es 2) – vertretbar, aber das Wiki meint „etwa ein Drittel der Fälle“ (Häufigkeit), keine Obergrenze. Rolle wählt der Spieler, Gesinnung der Storyteller ✓. | https://wiki.bloodontheclocktower.com/Travellers |
| Drunk | drunk_as empath ✓ | https://wiki.bloodontheclocktower.com/Drunk |
| Virgin-Hinweis | FEHLER: „Die Virgin reagiert nur auf die erste Nominierung durch einen Townsfolk“ – falsch. Die Fähigkeit ist mit der **ersten** Nominierung verbraucht, egal wer nominiert; nur wenn dieser Nominierer Townsfolk ist (oder der Spy so registriert), wird er hingerichtet. Korrektur: „Die erste Nominierung verbraucht die Virgin-Fähigkeit; ist der Nominierer Townsfolk, wird er sofort hingerichtet.“ | https://wiki.bloodontheclocktower.com/Virgin |
| Bluffs | Washerwoman/Investigator/Undertaker (+Butler) ✓ | – |
| Exil-Hinweis | OK („Exil zählt nicht als Hinrichtung“). Empfehlung: Schwelle ergänzen – mindestens die Hälfte **aller** Spieler (auch Tote) muss zustimmen; jeder Traveller höchstens einmal pro Tag; Fähigkeiten wirken nicht auf Exile. | https://wiki.bloodontheclocktower.com/Travellers |
| Nacht 1 / Traveller | Anmerkung: Bureaucrat und Thief wachen **jede** Nacht (auch Nacht 1) auf; first_night nennt sie nicht. Hinweis ergänzen „gewählte Traveller (Bureaucrat/Thief) laut Nachtbogen wecken“. | https://wiki.bloodontheclocktower.com/Bureaucrat, https://wiki.bloodontheclocktower.com/Thief |

**Korrektur:** Virgin-Satz korrigieren.

### tb-20-grosses-fest – **BESTANDEN MIT ANMERKUNGEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung 15er-Kern | 7 TF / 4 OS / 3 MI / 1 DE = 15 ✓ (Basis 15: 9/2/3/1; Baron +2 OS → 7/4/3/1) | https://wiki.bloodontheclocktower.com/Setup |
| Traveller-Angaben | 5 Traveller = 20 − 15 ✓; Pool Scapegoat, Gunslinger, Beggar, Bureaucrat, Thief = offizielle TB-Empfehlung ✓; evil_max 1 bei 5·⅓ ≈ 1.67 (abgerundet – gerundet wäre es 2) – vertretbar, aber das Wiki meint „etwa ein Drittel der Fälle“ (Häufigkeit), keine Obergrenze. Rolle wählt der Spieler, Gesinnung der Storyteller ✓. | https://wiki.bloodontheclocktower.com/Travellers |
| Drunk | drunk_as chef, Nacht-1-Position ✓ | https://wiki.bloodontheclocktower.com/Drunk |
| Bluffs | Washerwoman/Monk/Soldier ✓ | – |
| Saint | ✓ | https://wiki.bloodontheclocktower.com/Saint |
| Exil-Hinweis | OK („Exil zählt nicht als Hinrichtung“). Empfehlung: Schwelle ergänzen – mindestens die Hälfte **aller** Spieler (auch Tote) muss zustimmen; jeder Traveller höchstens einmal pro Tag; Fähigkeiten wirken nicht auf Exile. | https://wiki.bloodontheclocktower.com/Travellers |
| Nacht 1 / Traveller | Anmerkung: Bureaucrat und Thief wachen **jede** Nacht (auch Nacht 1) auf; first_night nennt sie nicht. Hinweis ergänzen „gewählte Traveller (Bureaucrat/Thief) laut Nachtbogen wecken“. | https://wiki.bloodontheclocktower.com/Bureaucrat, https://wiki.bloodontheclocktower.com/Thief |

### Vorschlag für regeldetails.md

- **Virgin:** Die **erste** Nominierung verbraucht die Fähigkeit – egal ob der Nominierer Townsfolk ist; nur ein Townsfolk-Nominierer (oder Spy) wird hingerichtet. Formulierung „reagiert nur auf Townsfolk-Nominierungen“ ist falsch. [Wiki](https://wiki.bloodontheclocktower.com/Virgin)
- **Traveller (16–20):** Scarlet-Woman-Grenze immer mit „(Traveller zählen nicht)“; Exil braucht Zustimmung von mind. der Hälfte **aller** Spieler (auch Tote), ist keine Hinrichtung, Fähigkeiten wirken nicht darauf; Bureaucrat/Thief wachen jede Nacht inkl. Nacht 1. [Travellers](https://wiki.bloodontheclocktower.com/Travellers), [Scarlet Woman](https://wiki.bloodontheclocktower.com/Scarlet_Woman)
- **Böse Traveller:** „etwa ein Drittel der Fälle“ ist eine Häufigkeit, keine harte Obergrenze. [Travellers](https://wiki.bloodontheclocktower.com/Travellers)

## Balance-Kritik

Kennzahlen (`botc score`): Einsteiger z=+1,18 / P2 · Fortgeschritten z=+0,18 / P63 · Experte z=−0,98 / P63.
Fünf Traveller (Pool = alle fünf empfohlenen, keine Auswahl mehr), `evil_max: 1`.

### tb-20-einsteiger – „Die ganze Stadt“ – OK MIT ANMERKUNGEN
- **Böse optimal:** Spy zeigt dem Imp den Drunk-Soldier und den Ravenkeeper; Poisoner auf Empath/FT. Ein böser Traveller gibt eine sichere Stimme.
- **Gut optimal:** Washerwoman, Investigator, Chef, Empath, FT, Undertaker – sehr viel Info; Virgin bestätigt. Dämonenfund Tag 3.
- Gut-lastig, passend. Komplexität P2 ist sehr niedrig – für 20 Spieler gut, weil die Rundengröße selbst die Komplexität ist.
- Einsteiger mit 20 Spielern und fünf Travellern: organisatorisch das eigentliche Risiko. **Vorschlag:** `evil_max: 0` für Einsteiger; Thief/Gunslinger nur an erfahrene Gäste.

### tb-20-stadt-der-helden – „Stadt der Helden“ – ÜBERARBEITEN
- **Böse optimal:** Spy kennt Slayer, Virgin, Soldier, Monk, Mayor – das ganze „Helden“-Konzept liegt offen. Poisoner sitzt auf dem Fortune Teller, der die **einzige** laufende Infoquelle ist (Empath ist der Drunk, kein Undertaker). Imp meidet Soldier, tötet FT.
- **Gut optimal:** Librarian, Chef, Ravenkeeper (vom Spy entwertet), Virgin-Test; danach praktisch blind. Gut gewinnt nur über einen frühen Slayer-Treffer oder das Mayor-Finale.
- z=+0,18 ist zu freundlich; ich sehe die Variante klar böse-lastig. `tb-no-repeating-info` greift nur knapp nicht (FT vorhanden).
- **Vorschlag:** Soldier → **Undertaker** (Bluffs washerwoman, investigator, soldier): z=+0,35, P63, validiert. Bringt eine zweite laufende Infoquelle, entfernt Spy+Soldier und lässt das Heldenthema (Slayer, Virgin, Monk, Mayor) intakt.

### tb-20-grosses-fest – „Das große Fest“ – OK MIT ANMERKUNGEN
- **Böse/Gut optimal:** wie die übrigen Baron-Varianten; Drunk-Chef ist die schwächste Drunk-Täuschung (Chef-Zahl ist ohnehin vage) – hier verliert Böse am wenigsten durch eine Enttarnung, gewinnt aber auch wenig.
- Experte mit fünf Travellern und möglichem bösen Traveller: Das Endspiel wird von Traveller-Stimmen mitbestimmt; bei Baron-Lastigkeit plus bösem Gunslinger/Thief wird es eng für Gut. Vertretbar für Experten.
- Fünfter identischer Böse-Kern im Block – mit den Vorschlägen für 17/19 wäre die Wiederholung gebrochen.


## Regelprüfung (Runde 2)

Geprüft: Commit 2496677 (`git show HEAD -- setups/`). Validator: 0 Fehler, 1 Warnung (tb-17-bankett, quittiert), sonst nur Hinweise. Neu belegt im Wiki: Travellers, Scarlet Woman, Bureaucrat, Gunslinger. Unveränderte, in Runde 1 bestandene Aussagen nicht erneut geprüft.

### tb-20-einsteiger – **BESTANDEN MIT ANMERKUNGEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Virgin-Satz (R1-Fehler) | BEHOBEN: „Die erste Nominierung verbraucht die Virgin-Fähigkeit; ist der Nominierende ein Townsfolk (der Spy darf so registrieren), wird er sofort hingerichtet.“ ✓ | https://wiki.bloodontheclocktower.com/Virgin |
| Starpass/Scarlet Woman (R1) | BEHOBEN: „(Traveller zählen nicht)“ ergänzt ✓; Starpass ohne Spielerzahl-Bedingung ✓ | https://wiki.bloodontheclocktower.com/Scarlet_Woman |
| rationale Scarlet Woman (R1) | BEHOBEN: „(Traveller zählen nicht)“ ✓ | https://wiki.bloodontheclocktower.com/Scarlet_Woman |
| Saint-Bluff | „von einer Hinrichtung abschrecken“ ✓ | – |
| Traveller | evil_max 1 → 0, „alle gut halten“ konsistent ✓ | https://wiki.bloodontheclocktower.com/Travellers |
| Traveller-watch_out (neu) | Bureaucrat/Thief wachen jede Nacht inkl. Nacht 1 ✓; Exil: mind. Hälfte aller Spieler (Tote eingeschlossen) ✓, Fähigkeiten wirken nicht ✓, keine Hinrichtung ✓ | https://wiki.bloodontheclocktower.com/Travellers, https://wiki.bloodontheclocktower.com/Bureaucrat |
| Traveller-Notiz (neu) | ANMERKUNG: „jeder verändert Abstimmungen oder Hinrichtungen auf eigene Weise“ trifft auf den Gunslinger nicht zu – er tötet nach der ersten Auszählung einen Abstimmenden, ändert aber weder Stimmen noch Hinrichtung. Vorschlag: „jeder greift auf eigene Weise in Abstimmungen oder Hinrichtungen ein“. | https://wiki.bloodontheclocktower.com/Gunslinger |

### tb-20-stadt-der-helden – **BESTANDEN MIT ANMERKUNGEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung (neu: Soldier → Undertaker) | 9/2/3/1 + 5 Traveller ✓ | https://wiki.bloodontheclocktower.com/Setup |
| Virgin-Satz (R1-Fehler) | BEHOBEN: „Die erste Nominierung verbraucht die Virgin-Fähigkeit; ist der Nominierende ein Townsfolk (der Spy darf so registrieren), wird er sofort hingerichtet.“ ✓ | https://wiki.bloodontheclocktower.com/Virgin |
| Undertaker (neu) | nicht in Nacht 1 ✓; „wacht nur in Nächten nach einer Hinrichtung auf“ ✓ (Exil zählt nicht) | https://wiki.bloodontheclocktower.com/Undertaker |
| Bluffs (neu) | Washerwoman/Investigator/Soldier (+Butler) nicht im Spiel ✓; Undertaker aus Bluffs entfernt ✓ | – |
| rationale (neu) | Heldenrollen Slayer, Virgin, Monk, Mayor + FT/Undertaker alle im Spiel ✓; kein Soldier-Rest ✓. ANMERKUNG: Klammer „(Überarbeitet nach Balance-Kritik: Soldier durch Undertaker ersetzt.)“ ist Änderungshistorie, keine Begründung – in Commit/Review verschieben. | – |
| Traveller-watch_out (neu) | Bureaucrat/Thief wachen jede Nacht inkl. Nacht 1 ✓; Exil: mind. Hälfte aller Spieler (Tote eingeschlossen) ✓, Fähigkeiten wirken nicht ✓, keine Hinrichtung ✓ | https://wiki.bloodontheclocktower.com/Travellers, https://wiki.bloodontheclocktower.com/Bureaucrat |

### tb-20-grosses-fest – **BESTANDEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Traveller-Notiz (neu) | Satz zu bösem Gunslinger/Thief passt zu evil_max 1 ✓ | https://wiki.bloodontheclocktower.com/Travellers |
| Traveller-watch_out (neu) | Bureaucrat/Thief wachen jede Nacht inkl. Nacht 1 ✓; Exil: mind. Hälfte aller Spieler (Tote eingeschlossen) ✓, Fähigkeiten wirken nicht ✓, keine Hinrichtung ✓ | https://wiki.bloodontheclocktower.com/Travellers, https://wiki.bloodontheclocktower.com/Bureaucrat |
