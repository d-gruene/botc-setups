# Prüfbericht Trouble Brewing – 17 Spieler

## Regelprüfung

Validator (`python3 -m botc validate ../setups/trouble-brewing -v`): 0 Fehler, 0 Warnungen, nur Hinweise. Kern 15 Charaktere + 2 Traveller = 17 ✓. Geprüft gegen Wiki: Travellers, Scapegoat, Gunslinger, Beggar, Bureaucrat, Thief, Virgin, Scarlet Woman.

### tb-17-einsteiger – **DURCHGEFALLEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung 15er-Kern | 9 TF / 2 OS / 3 MI / 1 DE = 15 ✓ (Basis 15: 9/2/3/1) | https://wiki.bloodontheclocktower.com/Setup |
| Traveller-Angaben | 2 Traveller = 17 − 15 ✓; Pool Scapegoat, Gunslinger, Beggar, Bureaucrat, Thief = offizielle TB-Empfehlung ✓; evil_max 0 bei 2·⅓ ≈ 0.67 (abgerundet – gerundet wäre es 1) – vertretbar, aber das Wiki meint „etwa ein Drittel der Fälle“ (Häufigkeit), keine Obergrenze. Rolle wählt der Spieler, Gesinnung der Storyteller ✓. | https://wiki.bloodontheclocktower.com/Travellers |
| Drunk | drunk_as chef, Nacht 1 an Chef-Position ✓ | https://wiki.bloodontheclocktower.com/Drunk |
| Virgin-Hinweis | FEHLER: „Die Virgin reagiert nur auf die erste Nominierung durch einen Townsfolk“ – falsch. Die Fähigkeit ist mit der **ersten** Nominierung verbraucht, egal wer nominiert; nur wenn dieser Nominierer Townsfolk ist (oder der Spy so registriert), wird er hingerichtet. Korrektur: „Die erste Nominierung verbraucht die Virgin-Fähigkeit; ist der Nominierer Townsfolk, wird er sofort hingerichtet.“ | https://wiki.bloodontheclocktower.com/Virgin |
| Starpass / Scarlet Woman | OK, aber unvollständig: Bei 16–20 Spielern fehlt „(Traveller zählen nicht)“ bei der Fünf-Lebende-Grenze. Ergänzen, sonst zählt der Storyteller Traveller mit. | https://wiki.bloodontheclocktower.com/Scarlet_Woman |
| Bluffs | Ravenkeeper/Mayor/Butler ✓; Outsider-Bluff begründet ✓ | – |
| Exil-Hinweis | OK („Exil zählt nicht als Hinrichtung“). Empfehlung: Schwelle ergänzen – mindestens die Hälfte **aller** Spieler (auch Tote) muss zustimmen; jeder Traveller höchstens einmal pro Tag; Fähigkeiten wirken nicht auf Exile. | https://wiki.bloodontheclocktower.com/Travellers |
| Nacht 1 / Traveller | Anmerkung: Bureaucrat und Thief wachen **jede** Nacht (auch Nacht 1) auf; first_night nennt sie nicht. Hinweis ergänzen „gewählte Traveller (Bureaucrat/Thief) laut Nachtbogen wecken“. | https://wiki.bloodontheclocktower.com/Bureaucrat, https://wiki.bloodontheclocktower.com/Thief |
| Traveller-Hinweis Abstimmen | Anmerkung: „Gunslinger und Thief greifen stärker ins Abstimmen ein“ ist schief – Bureaucrat (3 Stimmen) und Beggar (Stimmmarker nötig) verändern das Abstimmen ebenso; der Gunslinger tötet einen Abstimmenden, statt Stimmen zu ändern. Das Wiki gibt keine Einsteigerempfehlung. | https://wiki.bloodontheclocktower.com/Gunslinger, https://wiki.bloodontheclocktower.com/Beggar |

**Korrektur:** Virgin-Satz korrigieren; „(Traveller zählen nicht)“ ergänzen.

### tb-17-falsche-propheten – **DURCHGEFALLEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung 15er-Kern | 9 TF / 2 OS / 3 MI / 1 DE = 15 ✓ (Basis 15: 9/2/3/1) | https://wiki.bloodontheclocktower.com/Setup |
| Traveller-Angaben | 2 Traveller = 17 − 15 ✓; Pool Scapegoat, Gunslinger, Beggar, Bureaucrat, Thief = offizielle TB-Empfehlung ✓; evil_max 0 bei 2·⅓ ≈ 0.67 (abgerundet – gerundet wäre es 1) – vertretbar, aber das Wiki meint „etwa ein Drittel der Fälle“ (Häufigkeit), keine Obergrenze. Rolle wählt der Spieler, Gesinnung der Storyteller ✓. | https://wiki.bloodontheclocktower.com/Travellers |
| Drunk | drunk_as fortuneteller, Nacht-1-Position ✓; Spy kann für Empath als gut registrieren ✓ | https://wiki.bloodontheclocktower.com/Spy |
| Virgin-Hinweis | FEHLER: „Die Virgin reagiert nur auf die erste Nominierung durch einen Townsfolk“ – falsch. Die Fähigkeit ist mit der **ersten** Nominierung verbraucht, egal wer nominiert; nur wenn dieser Nominierer Townsfolk ist (oder der Spy so registriert), wird er hingerichtet. Korrektur: „Die erste Nominierung verbraucht die Virgin-Fähigkeit; ist der Nominierer Townsfolk, wird er sofort hingerichtet.“ | https://wiki.bloodontheclocktower.com/Virgin |
| Tipp Drunk/Mayor | Anmerkung: „Drunk-Antworten nicht gezielt auf den Mayor lenken“ unklar – Ziele wählt der Drunk-Spieler, der Storyteller nur Ja/Nein. Präzisieren. | https://wiki.bloodontheclocktower.com/Drunk |
| Bluffs | Washerwoman/Monk/Soldier (+Butler) ✓ | – |
| Exil-Hinweis | OK („Exil zählt nicht als Hinrichtung“). Empfehlung: Schwelle ergänzen – mindestens die Hälfte **aller** Spieler (auch Tote) muss zustimmen; jeder Traveller höchstens einmal pro Tag; Fähigkeiten wirken nicht auf Exile. | https://wiki.bloodontheclocktower.com/Travellers |
| Nacht 1 / Traveller | Anmerkung: Bureaucrat und Thief wachen **jede** Nacht (auch Nacht 1) auf; first_night nennt sie nicht. Hinweis ergänzen „gewählte Traveller (Bureaucrat/Thief) laut Nachtbogen wecken“. | https://wiki.bloodontheclocktower.com/Bureaucrat, https://wiki.bloodontheclocktower.com/Thief |

**Korrektur:** Virgin-Satz korrigieren.

### tb-17-bankett-des-barons – **BESTANDEN MIT ANMERKUNGEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung 15er-Kern | 7 TF / 4 OS / 3 MI / 1 DE = 15 ✓ (Basis 15: 9/2/3/1; Baron +2 OS → 7/4/3/1) | https://wiki.bloodontheclocktower.com/Setup |
| Traveller-Angaben | 2 Traveller = 17 − 15 ✓; Pool Scapegoat, Gunslinger, Beggar, Bureaucrat, Thief = offizielle TB-Empfehlung ✓; evil_max 0 bei 2·⅓ ≈ 0.67 (abgerundet – gerundet wäre es 1) – vertretbar, aber das Wiki meint „etwa ein Drittel der Fälle“ (Häufigkeit), keine Obergrenze. Rolle wählt der Spieler, Gesinnung der Storyteller ✓. | https://wiki.bloodontheclocktower.com/Travellers |
| Drunk | drunk_as monk, „Schutz wirkt nie“ ✓; Monk nicht Nacht 1 ✓ | https://wiki.bloodontheclocktower.com/Drunk |
| Bluffs | Investigator/Chef/Soldier ✓ | – |
| Sprache | „Saint und einen Drunk“ → „ein Drunk“ | – |
| Exil-Hinweis | OK („Exil zählt nicht als Hinrichtung“). Empfehlung: Schwelle ergänzen – mindestens die Hälfte **aller** Spieler (auch Tote) muss zustimmen; jeder Traveller höchstens einmal pro Tag; Fähigkeiten wirken nicht auf Exile. | https://wiki.bloodontheclocktower.com/Travellers |
| Nacht 1 / Traveller | Anmerkung: Bureaucrat und Thief wachen **jede** Nacht (auch Nacht 1) auf; first_night nennt sie nicht. Hinweis ergänzen „gewählte Traveller (Bureaucrat/Thief) laut Nachtbogen wecken“. | https://wiki.bloodontheclocktower.com/Bureaucrat, https://wiki.bloodontheclocktower.com/Thief |

### Vorschlag für regeldetails.md

- **Virgin:** Die **erste** Nominierung verbraucht die Fähigkeit – egal ob der Nominierer Townsfolk ist; nur ein Townsfolk-Nominierer (oder Spy) wird hingerichtet. Formulierung „reagiert nur auf Townsfolk-Nominierungen“ ist falsch. [Wiki](https://wiki.bloodontheclocktower.com/Virgin)
- **Traveller (16–20):** Scarlet-Woman-Grenze immer mit „(Traveller zählen nicht)“; Exil braucht Zustimmung von mind. der Hälfte **aller** Spieler (auch Tote), ist keine Hinrichtung, Fähigkeiten wirken nicht darauf; Bureaucrat/Thief wachen jede Nacht inkl. Nacht 1. [Travellers](https://wiki.bloodontheclocktower.com/Travellers), [Scarlet Woman](https://wiki.bloodontheclocktower.com/Scarlet_Woman)
- **Böse Traveller:** „etwa ein Drittel der Fälle“ ist eine Häufigkeit, keine harte Obergrenze. [Travellers](https://wiki.bloodontheclocktower.com/Travellers)

## Balance-Kritik

Kennzahlen (`botc score`): Einsteiger z=+0,85 / P22 · Fortgeschritten z=+0,35 / P63 · Experte z=−0,98 / P63.
Traveller gehen nicht in die Heuristik ein.

### tb-17-einsteiger – „Zwei Gäste, viele Fragen“ – OK MIT ANMERKUNGEN
- **Böse optimal:** Spy + Poisoner + Drunk-Chef + Recluse = vier Fehlinformationsquellen in einer Einsteigerrunde. Spy sieht den Soldier und den Drunk; der Imp tötet gezielt Empath/Fortune Teller, Poisoner vergiftet den Undertaker an Hinrichtungstagen.
- **Gut optimal:** Washerwoman, Librarian, Investigator, Empath, FT – solide; die Virgin kann einen Townsfolk bestätigen. Dämonenfund Tag 3–4 realistisch.
- Für Einsteiger ist die *Art* der Verwirrung (Drunk + Recluse-Registrierung + Spy-Registrierung) anspruchsvoller als die Zahl z=+0,85 vermuten lässt – der Drunk-Chef ist harmlos, die Erklärung „wer hat gelogen und warum?“ nach dem Spiel nicht.
- **Vorschlag:** Recluse → Butler (Bluffs: ravenkeeper, mayor, recluse): z=+1,18, Komplexität P2, validiert (Night-1-Liste anpassen). Weniger Registrierungsregeln, Butler wacht nachts auf (gut für Einsteiger).
- **Traveller:** 2, `evil_max: 0` – richtig.

### tb-17-falsche-propheten – „Falsche Propheten“ – OK
- **Böse optimal:** Drunk hält sich für den Fortune Teller – die Imp-Suche von Gut läuft ins Leere. Spy kennt Slayer/Virgin/Mayor/Ravenkeeper; Imp meidet Ravenkeeper, Poisoner sitzt auf dem Empath.
- **Gut optimal:** Librarian, Investigator, Chef, Empath, Undertaker; Ravenkeeper kaum relevant (Spy). Die „FT-Ja“ sind wertlos, das fällt erst über Widersprüche mit Empath/Undertaker auf – das ist das Spiel.
- Die einzige Fortgeschrittenen-Variante im Block, deren Drunk nicht Empath ist – gut so.
- Heuristik +0,35 plausibel; Spy+Slayer/Mayor-Effekt wie bei 16 nicht erfasst.

### tb-17-bankett-des-barons – „Das Bankett des Barons“ – ÜBERARBEITEN (Abwechslung)
- **Böse optimal / Gut optimal:** identisch zu 16/18/19/20-Experte (Baron + Poisoner + Scarlet Woman, alle vier Outsider, Empath + FT + Undertaker + Mayor). Drunk-Monk schützt nie – Gut verliert einen Schutz, den es zu haben glaubt.
- Spielerisch in Ordnung (−0,98), aber fünfmal derselbe Böse-Kern über 16–20 ist zu eintönig.
- **Vorschlag:** Minions **Baron + Spy + Scarlet Woman** (Poisoner raus), sonst unverändert; Spy in Nacht 1 ergänzen, `tb-spy-saint` quittieren. z=−0,98, P63, validiert. Spielgefühl deutlich anders: Infos sind verlässlich (kein Gift), aber Böse kennt Saint, Mayor und den Drunk und spielt auf Saint-Hinrichtung und Spy-Registrierung. Begründung für die Quittung: Bei 17 Spielern claimt der Saint fast immer früh öffentlich; der Spy-Vorteil liegt eher im Kennen von Drunk/Mayor.
- **Traveller:** 2, `evil_max: 0` – richtig.


## Regelprüfung (Runde 2)

Geprüft: Commit 2496677 (`git show HEAD -- setups/`). Validator: 0 Fehler, 1 Warnung (tb-17-bankett, quittiert), sonst nur Hinweise. Neu belegt im Wiki: Travellers, Scarlet Woman, Bureaucrat, Gunslinger. Unveränderte, in Runde 1 bestandene Aussagen nicht erneut geprüft.

### tb-17-einsteiger – **BESTANDEN MIT ANMERKUNGEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Virgin-Satz (R1-Fehler) | BEHOBEN: „Die erste Nominierung verbraucht die Virgin-Fähigkeit; ist der Nominierende ein Townsfolk (der Spy darf so registrieren), wird er sofort hingerichtet.“ ✓ | https://wiki.bloodontheclocktower.com/Virgin |
| Starpass/Scarlet Woman (R1) | BEHOBEN: „(Traveller zählen nicht)“ ergänzt ✓; Starpass ohne Spielerzahl-Bedingung ✓ | https://wiki.bloodontheclocktower.com/Scarlet_Woman |
| Traveller-watch_out (neu) | Bureaucrat/Thief wachen jede Nacht inkl. Nacht 1 ✓; Exil: mind. Hälfte aller Spieler (Tote eingeschlossen) ✓, Fähigkeiten wirken nicht ✓, keine Hinrichtung ✓ | https://wiki.bloodontheclocktower.com/Travellers, https://wiki.bloodontheclocktower.com/Bureaucrat |
| Traveller-Notiz (neu) | ANMERKUNG: „jeder verändert Abstimmungen oder Hinrichtungen auf eigene Weise“ trifft auf den Gunslinger nicht zu – er tötet nach der ersten Auszählung einen Abstimmenden, ändert aber weder Stimmen noch Hinrichtung. Vorschlag: „jeder greift auf eigene Weise in Abstimmungen oder Hinrichtungen ein“. | https://wiki.bloodontheclocktower.com/Gunslinger |

### tb-17-falsche-propheten – **BESTANDEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Virgin-Satz (R1-Fehler) | BEHOBEN: „Die erste Nominierung verbraucht die Virgin-Fähigkeit; ist der Nominierende ein Townsfolk (der Spy darf so registrieren), wird er sofort hingerichtet.“ ✓ | https://wiki.bloodontheclocktower.com/Virgin |
| Tipp Drunk (R1) | BEHOBEN: „Ja/Nein-Antworten des Drunk-Fortune-Tellers … stimmig“ – steuert nur, was der Storyteller entscheidet ✓ | https://wiki.bloodontheclocktower.com/Drunk |
| Traveller-watch_out (neu) | Bureaucrat/Thief wachen jede Nacht inkl. Nacht 1 ✓; Exil: mind. Hälfte aller Spieler (Tote eingeschlossen) ✓, Fähigkeiten wirken nicht ✓, keine Hinrichtung ✓ | https://wiki.bloodontheclocktower.com/Travellers, https://wiki.bloodontheclocktower.com/Bureaucrat |

### tb-17-bankett-des-barons – **DURCHGEFALLEN** (eine Zeile)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung (neu: Baron/Spy/SW) | 7/4/3/1 + 2 Traveller ✓ | https://wiki.bloodontheclocktower.com/Baron |
| Nacht 1 | Poisoner entfernt, Spy nach Butler ergänzt ✓ (… Fortune Teller → Butler → Spy) | https://wiki.bloodontheclocktower.com/Spy |
| Spy-Registrierung | „gut, Townsfolk oder Outsider (nie als Dämon)“ ✓ – relevant für Washerwoman, Librarian, Empath, FT im Spiel | https://wiki.bloodontheclocktower.com/Spy |
| Quittung tb-spy-saint | Ehrlich begründet (Abwechslung belegt: 16/18/19/20 Baron+Poisoner+SW; Balance-Kritik schlug den Tausch vor; z −0,98 per `botc score` bestätigt) ✓ | reviews/trouble-brewing/block-16-20.md |
| rationale | „Spy und Scarlet Woman machen Böse robust“, „ein Drunk“ ✓ | – |
| Veralteter Satz | FEHLER: watch_out „Wird der Saint hingerichtet, gewinnt Böse sofort – außer er ist vergiftet.“ – ohne Poisoner gibt es in dieser Variante keine Vergiftung; der Vorbehalt stammt aus der Poisoner-Version. | https://wiki.bloodontheclocktower.com/Saint |
| Traveller-watch_out (neu) | Bureaucrat/Thief wachen jede Nacht inkl. Nacht 1 ✓; Exil: mind. Hälfte aller Spieler (Tote eingeschlossen) ✓, Fähigkeiten wirken nicht ✓, keine Hinrichtung ✓ | https://wiki.bloodontheclocktower.com/Travellers, https://wiki.bloodontheclocktower.com/Bureaucrat |

**Korrektur:** „Wird der Saint hingerichtet, gewinnt Böse sofort (kein Poisoner im Spiel – der Saint ist hier nie vergiftet).“ oder schlicht „… gewinnt Böse sofort.“
