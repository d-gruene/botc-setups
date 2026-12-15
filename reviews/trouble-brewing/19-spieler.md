# Prüfbericht Trouble Brewing – 19 Spieler

## Regelprüfung

Validator (`python3 -m botc validate ../setups/trouble-brewing -v`): 0 Fehler, 0 Warnungen, nur Hinweise. Kern 15 Charaktere + 4 Traveller = 19 ✓. Geprüft gegen Wiki: Travellers, Scapegoat, Gunslinger, Beggar, Bureaucrat, Thief, Virgin, Scarlet Woman.

### tb-19-einsteiger – **DURCHGEFALLEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung 15er-Kern | 9 TF / 2 OS / 3 MI / 1 DE = 15 ✓ (Basis 15: 9/2/3/1) | https://wiki.bloodontheclocktower.com/Setup |
| Traveller-Angaben | 4 Traveller = 19 − 15 ✓; Pool Scapegoat, Gunslinger, Beggar, Bureaucrat, Thief = offizielle TB-Empfehlung ✓; evil_max 1 bei 4·⅓ ≈ 1.33 (abgerundet) – vertretbar, aber das Wiki meint „etwa ein Drittel der Fälle“ (Häufigkeit), keine Obergrenze. Rolle wählt der Spieler, Gesinnung der Storyteller ✓. | https://wiki.bloodontheclocktower.com/Travellers |
| Virgin-Hinweis | FEHLER: „Die Virgin reagiert nur auf die erste Nominierung durch einen Townsfolk“ – falsch. Die Fähigkeit ist mit der **ersten** Nominierung verbraucht, egal wer nominiert; nur wenn dieser Nominierer Townsfolk ist (oder der Spy so registriert), wird er hingerichtet. Korrektur: „Die erste Nominierung verbraucht die Virgin-Fähigkeit; ist der Nominierer Townsfolk, wird er sofort hingerichtet.“ | https://wiki.bloodontheclocktower.com/Virgin |
| Starpass / Scarlet Woman | OK, aber unvollständig: Bei 16–20 Spielern fehlt „(Traveller zählen nicht)“ bei der Fünf-Lebende-Grenze. Ergänzen, sonst zählt der Storyteller Traveller mit. | https://wiki.bloodontheclocktower.com/Scarlet_Woman |
| Bluffs | Washerwoman/Undertaker/Mayor (+Saint) ✓ | – |
| rationale | Inforollen-Aufzählung stimmt ✓; „Virgin bestätigt Townsfolk“ – nur mit Spy-Vorbehalt | https://wiki.bloodontheclocktower.com/Virgin |
| Exil-Hinweis | OK („Exil zählt nicht als Hinrichtung“). Empfehlung: Schwelle ergänzen – mindestens die Hälfte **aller** Spieler (auch Tote) muss zustimmen; jeder Traveller höchstens einmal pro Tag; Fähigkeiten wirken nicht auf Exile. | https://wiki.bloodontheclocktower.com/Travellers |
| Nacht 1 / Traveller | Anmerkung: Bureaucrat und Thief wachen **jede** Nacht (auch Nacht 1) auf; first_night nennt sie nicht. Hinweis ergänzen „gewählte Traveller (Bureaucrat/Thief) laut Nachtbogen wecken“. | https://wiki.bloodontheclocktower.com/Bureaucrat, https://wiki.bloodontheclocktower.com/Thief |
| Traveller-Hinweis Abstimmen | Anmerkung: „Gunslinger und Thief greifen stärker ins Abstimmen ein“ ist schief – Bureaucrat (3 Stimmen) und Beggar (Stimmmarker nötig) verändern das Abstimmen ebenso; der Gunslinger tötet einen Abstimmenden, statt Stimmen zu ändern. Das Wiki gibt keine Einsteigerempfehlung. | https://wiki.bloodontheclocktower.com/Gunslinger, https://wiki.bloodontheclocktower.com/Beggar |

**Korrektur:** Virgin-Satz korrigieren; Traveller-Zählhinweis ergänzen.

### tb-19-maskenball – **DURCHGEFALLEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung 15er-Kern | 9 TF / 2 OS / 3 MI / 1 DE = 15 ✓ (Basis 15: 9/2/3/1) | https://wiki.bloodontheclocktower.com/Setup |
| Traveller-Angaben | 4 Traveller = 19 − 15 ✓; Pool Scapegoat, Gunslinger, Beggar, Bureaucrat, Thief = offizielle TB-Empfehlung ✓; evil_max 1 bei 4·⅓ ≈ 1.33 (abgerundet) – vertretbar, aber das Wiki meint „etwa ein Drittel der Fälle“ (Häufigkeit), keine Obergrenze. Rolle wählt der Spieler, Gesinnung der Storyteller ✓. | https://wiki.bloodontheclocktower.com/Travellers |
| Drunk | drunk_as empath ✓ | https://wiki.bloodontheclocktower.com/Drunk |
| Virgin-Hinweis | FEHLER: „Die Virgin reagiert nur auf die erste Nominierung durch einen Townsfolk“ – falsch. Die Fähigkeit ist mit der **ersten** Nominierung verbraucht, egal wer nominiert; nur wenn dieser Nominierer Townsfolk ist (oder der Spy so registriert), wird er hingerichtet. Korrektur: „Die erste Nominierung verbraucht die Virgin-Fähigkeit; ist der Nominierer Townsfolk, wird er sofort hingerichtet.“ | https://wiki.bloodontheclocktower.com/Virgin |
| rationale | Slayer, Virgin, Soldier, Monk, Mayor im Spiel ✓; Recluse/FT ✓ | – |
| Bluffs | Investigator/Chef/Ravenkeeper (+Butler) ✓ | – |
| Exil-Hinweis | OK („Exil zählt nicht als Hinrichtung“). Empfehlung: Schwelle ergänzen – mindestens die Hälfte **aller** Spieler (auch Tote) muss zustimmen; jeder Traveller höchstens einmal pro Tag; Fähigkeiten wirken nicht auf Exile. | https://wiki.bloodontheclocktower.com/Travellers |
| Nacht 1 / Traveller | Anmerkung: Bureaucrat und Thief wachen **jede** Nacht (auch Nacht 1) auf; first_night nennt sie nicht. Hinweis ergänzen „gewählte Traveller (Bureaucrat/Thief) laut Nachtbogen wecken“. | https://wiki.bloodontheclocktower.com/Bureaucrat, https://wiki.bloodontheclocktower.com/Thief |

**Korrektur:** Virgin-Satz korrigieren.

### tb-19-barons-hofstaat – **BESTANDEN MIT ANMERKUNGEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung 15er-Kern | 7 TF / 4 OS / 3 MI / 1 DE = 15 ✓ (Basis 15: 9/2/3/1; Baron +2 OS → 7/4/3/1) | https://wiki.bloodontheclocktower.com/Setup |
| Traveller-Angaben | 4 Traveller = 19 − 15 ✓; Pool Scapegoat, Gunslinger, Beggar, Bureaucrat, Thief = offizielle TB-Empfehlung ✓; evil_max 1 bei 4·⅓ ≈ 1.33 (abgerundet) – vertretbar, aber das Wiki meint „etwa ein Drittel der Fälle“ (Häufigkeit), keine Obergrenze. Rolle wählt der Spieler, Gesinnung der Storyteller ✓. | https://wiki.bloodontheclocktower.com/Travellers |
| Drunk | drunk_as virgin, „Fähigkeit wirkt nie“ ✓ | https://wiki.bloodontheclocktower.com/Virgin |
| Bluffs | Librarian/Ravenkeeper/Soldier ✓ | – |
| Saint | ✓ | https://wiki.bloodontheclocktower.com/Saint |
| Exil-Hinweis | OK („Exil zählt nicht als Hinrichtung“). Empfehlung: Schwelle ergänzen – mindestens die Hälfte **aller** Spieler (auch Tote) muss zustimmen; jeder Traveller höchstens einmal pro Tag; Fähigkeiten wirken nicht auf Exile. | https://wiki.bloodontheclocktower.com/Travellers |
| Nacht 1 / Traveller | Anmerkung: Bureaucrat und Thief wachen **jede** Nacht (auch Nacht 1) auf; first_night nennt sie nicht. Hinweis ergänzen „gewählte Traveller (Bureaucrat/Thief) laut Nachtbogen wecken“. | https://wiki.bloodontheclocktower.com/Bureaucrat, https://wiki.bloodontheclocktower.com/Thief |

### Vorschlag für regeldetails.md

- **Virgin:** Die **erste** Nominierung verbraucht die Fähigkeit – egal ob der Nominierer Townsfolk ist; nur ein Townsfolk-Nominierer (oder Spy) wird hingerichtet. Formulierung „reagiert nur auf Townsfolk-Nominierungen“ ist falsch. [Wiki](https://wiki.bloodontheclocktower.com/Virgin)
- **Traveller (16–20):** Scarlet-Woman-Grenze immer mit „(Traveller zählen nicht)“; Exil braucht Zustimmung von mind. der Hälfte **aller** Spieler (auch Tote), ist keine Hinrichtung, Fähigkeiten wirken nicht darauf; Bureaucrat/Thief wachen jede Nacht inkl. Nacht 1. [Travellers](https://wiki.bloodontheclocktower.com/Travellers), [Scarlet Woman](https://wiki.bloodontheclocktower.com/Scarlet_Woman)
- **Böse Traveller:** „etwa ein Drittel der Fälle“ ist eine Häufigkeit, keine harte Obergrenze. [Travellers](https://wiki.bloodontheclocktower.com/Travellers)

## Balance-Kritik

Kennzahlen (`botc score`): Einsteiger z=+1,35 / P22 · Fortgeschritten z=+0,35 / P63 · Experte z=−0,98 / P63.
Vier Traveller, `evil_max: 1`; die Heuristik bewertet das nicht.

### tb-19-einsteiger – „Offene Türen“ – OK
- **Böse optimal:** Spy kennt Virgin, Soldier, Ravenkeeper; Poisoner ist die einzige echte Fehlinfo, dazu Recluse-Registrierungen. Imp tötet Empath/FT früh.
- **Gut optimal:** Librarian, Investigator, Chef, Empath, FT – sehr viele Startinfos; Virgin bestätigt. Kein Undertaker: Hinrichtungen bleiben unbestätigt. Dämonenfund Tag 3.
- Deutlich gut-lastig wie gewollt. Mit 19 Spielern und vier Travellern ist das Gut-Polster sinnvoll – große Runden sind für Neulinge chaotisch.
- **Traveller:** Für Einsteiger `evil_max: 0` empfohlen und Pool auf vier begrenzen (Thief streichen) – bei count 4 zulässig.

### tb-19-maskenball – „Maskenball“ – OK MIT ANMERKUNGEN
- **Böse optimal:** Drunk-Empath, Spy kennt Slayer/Virgin/Soldier/Mayor (Spy+Soldier-Lint). Imp bluffed Investigator/Chef.
- **Gut optimal:** Washerwoman, Librarian, FT, Undertaker; Monk + Soldier + Mayor schützen. Slayer-Schuss Tag 2–3.
- Drittes Mal Drunk-als-Empath im Fortgeschrittenen-Block. **Vorschlag:** `drunk_as: investigator` (Bluffs: empath, chef, ravenkeeper): z=+0,52, P63, validiert. Der falsche Investigator beschuldigt dann gute Spieler als Minion – anderes Spielgefühl.

### tb-19-barons-hofstaat – „Des Barons Hofstaat“ – ÜBERARBEITEN (Abwechslung)
- **Böse/Gut optimal:** wie 16/17/18/20-Experte; Besonderheit Drunk-Virgin: Ein Townsfolk nominiert die „Virgin“, nichts passiert – Gut verdächtigt den Nominierenden. Starker Effekt, passt zu Experte.
- Gleicher Kern (Empath + FT + Undertaker + Mayor + Monk) wie 16.
- **Vorschlag A (Rollen):** Townsfolk washerwoman, chef, empath, fortuneteller, undertaker, **slayer**, mayor; `drunk_as: monk` (Bluffs librarian, ravenkeeper, soldier): z=−0,98, P63, validiert. Bislang hat keine Experten-Variante einen Slayer.
- **Vorschlag B (Minions):** Baron + Spy + Scarlet Woman: z=−0,81, validiert mit Quittung `tb-spy-saint`. Nur nehmen, wenn 17 nicht schon diese Kombination bekommt.
- Verworfen: Baron + Poisoner + Spy → z=−1,48, P94 – am Profilrand und ohne Scarlet Woman sehr spitz (zwei Misinfo-Minions, Saint sichtbar).


## Regelprüfung (Runde 2)

Geprüft: Commit 2496677 (`git show HEAD -- setups/`). Validator: 0 Fehler, 1 Warnung (tb-17-bankett, quittiert), sonst nur Hinweise. Neu belegt im Wiki: Travellers, Scarlet Woman, Bureaucrat, Gunslinger. Unveränderte, in Runde 1 bestandene Aussagen nicht erneut geprüft.

### tb-19-einsteiger – **BESTANDEN MIT ANMERKUNGEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Virgin-Satz (R1-Fehler) | BEHOBEN: „Die erste Nominierung verbraucht die Virgin-Fähigkeit; ist der Nominierende ein Townsfolk (der Spy darf so registrieren), wird er sofort hingerichtet.“ ✓ | https://wiki.bloodontheclocktower.com/Virgin |
| Starpass/Scarlet Woman (R1) | BEHOBEN: „(Traveller zählen nicht)“ ergänzt ✓; Starpass ohne Spielerzahl-Bedingung ✓ | https://wiki.bloodontheclocktower.com/Scarlet_Woman |
| Traveller | evil_max 1 → 0, „alle gut halten“ konsistent ✓ | https://wiki.bloodontheclocktower.com/Travellers |
| Traveller-watch_out (neu) | Bureaucrat/Thief wachen jede Nacht inkl. Nacht 1 ✓; Exil: mind. Hälfte aller Spieler (Tote eingeschlossen) ✓, Fähigkeiten wirken nicht ✓, keine Hinrichtung ✓ | https://wiki.bloodontheclocktower.com/Travellers, https://wiki.bloodontheclocktower.com/Bureaucrat |
| Traveller-Notiz (neu) | ANMERKUNG: „jeder verändert Abstimmungen oder Hinrichtungen auf eigene Weise“ trifft auf den Gunslinger nicht zu – er tötet nach der ersten Auszählung einen Abstimmenden, ändert aber weder Stimmen noch Hinrichtung. Vorschlag: „jeder greift auf eigene Weise in Abstimmungen oder Hinrichtungen ein“. | https://wiki.bloodontheclocktower.com/Gunslinger |
| rationale (R1-Anmerkung, offen) | „die Virgin bestätigt Townsfolk“ – weiterhin ohne Spy-Vorbehalt; nicht falsch, aber der Spy kann so bestätigt werden. | https://wiki.bloodontheclocktower.com/Virgin |

### tb-19-maskenball – **BESTANDEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Virgin-Satz (R1-Fehler) | BEHOBEN: „Die erste Nominierung verbraucht die Virgin-Fähigkeit; ist der Nominierende ein Townsfolk (der Spy darf so registrieren), wird er sofort hingerichtet.“ ✓ | https://wiki.bloodontheclocktower.com/Virgin |
| Drunk (neu: investigator) | Investigator nicht im Spiel ✓, nicht unter Bluffs ✓; Nacht 1 an Investigator-Position (nach Librarian, vor Fortune Teller) ✓; rationale/watch_out angepasst, kein Empath-Rest ✓ | https://wiki.bloodontheclocktower.com/Drunk |
| Bluffs (neu) | Empath/Chef/Ravenkeeper (+Butler) nicht im Spiel ✓ | – |
| rationale | Slayer, Virgin, Soldier, Monk, Mayor alle im Spiel ✓ | – |
| Traveller-watch_out (neu) | Bureaucrat/Thief wachen jede Nacht inkl. Nacht 1 ✓; Exil: mind. Hälfte aller Spieler (Tote eingeschlossen) ✓, Fähigkeiten wirken nicht ✓, keine Hinrichtung ✓ | https://wiki.bloodontheclocktower.com/Travellers, https://wiki.bloodontheclocktower.com/Bureaucrat |

### tb-19-barons-hofstaat – **BESTANDEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung (neu: Monk → Slayer) | 7/4/3/1 + 4 Traveller ✓ | https://wiki.bloodontheclocktower.com/Baron |
| Drunk (neu: monk) | Monk nicht im Spiel ✓, nicht unter Bluffs ✓; nicht in Nacht 1 ✓; „sein Schutz wirkt nie“ ✓; kein Virgin-Rest ✓ | https://wiki.bloodontheclocktower.com/Drunk |
| Slayer (neu) | „Vergifteter oder betrunkener Slayer verbraucht seine Fähigkeit trotzdem“ ✓; nicht in Nacht 1 ✓ | https://wiki.bloodontheclocktower.com/Slayer |
| Bluffs | Librarian/Ravenkeeper/Soldier nicht im Spiel ✓ | – |
| Saint | „außer er ist vergiftet“ – Poisoner im Spiel ✓ | https://wiki.bloodontheclocktower.com/Saint |
| Traveller-watch_out (neu) | Bureaucrat/Thief wachen jede Nacht inkl. Nacht 1 ✓; Exil: mind. Hälfte aller Spieler (Tote eingeschlossen) ✓, Fähigkeiten wirken nicht ✓, keine Hinrichtung ✓ | https://wiki.bloodontheclocktower.com/Travellers, https://wiki.bloodontheclocktower.com/Bureaucrat |
