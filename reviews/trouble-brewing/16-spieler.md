# Prüfbericht Trouble Brewing – 16 Spieler

## Regelprüfung

Validator (`python3 -m botc validate ../setups/trouble-brewing -v`): 0 Fehler, 0 Warnungen, nur Hinweise. Kern 15 Charaktere + 1 Traveller = 16 ✓. Geprüft gegen Wiki: Travellers, Scapegoat, Gunslinger, Beggar, Bureaucrat, Thief, Virgin, Scarlet Woman.

### tb-16-einsteiger – **DURCHGEFALLEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung 15er-Kern | 9 TF / 2 OS / 3 MI / 1 DE = 15 ✓ (Basis 15: 9/2/3/1) | https://wiki.bloodontheclocktower.com/Setup |
| Traveller-Angaben | 1 Traveller = 16 − 15 ✓; Pool Scapegoat, Gunslinger, Beggar, Bureaucrat, Thief = offizielle TB-Empfehlung ✓; evil_max 0 bei 1·⅓ ≈ 0.33 (abgerundet) – vertretbar, aber das Wiki meint „etwa ein Drittel der Fälle“ (Häufigkeit), keine Obergrenze. Rolle wählt der Spieler, Gesinnung der Storyteller ✓. | https://wiki.bloodontheclocktower.com/Travellers |
| Zählangabe rationale | FEHLER: „Neun informationsstarke Townsfolk“ – nur 7 sind Inforollen (Washerwoman, Librarian, Chef, Empath, Fortune Teller, Undertaker, Ravenkeeper); Monk und Soldier sind Schutzrollen. | Nachgezählt |
| Nacht 1 | Reihenfolge und Vollständigkeit ✓ (kein Undertaker/Monk/Ravenkeeper in Nacht 1) | https://wiki.bloodontheclocktower.com/Setup |
| Bluffs | Investigator/Mayor/Saint nicht im Spiel, gut ✓. Anmerkung: „Saint-Bluff schützt vor Hinrichtung“ – nur abschreckend, kein Regel-Schutz. | https://wiki.bloodontheclocktower.com/Saint |
| Spy/Recluse-Hinweise | ✓ (Spy nie Dämon; Recluse-Falsch-Ja beim Fortune Teller) | https://wiki.bloodontheclocktower.com/Spy |
| Starpass / Scarlet Woman | OK, aber unvollständig: Bei 16–20 Spielern fehlt „(Traveller zählen nicht)“ bei der Fünf-Lebende-Grenze. Ergänzen, sonst zählt der Storyteller Traveller mit. | https://wiki.bloodontheclocktower.com/Scarlet_Woman |
| Exil-Hinweis | OK („Exil zählt nicht als Hinrichtung“). Empfehlung: Schwelle ergänzen – mindestens die Hälfte **aller** Spieler (auch Tote) muss zustimmen; jeder Traveller höchstens einmal pro Tag; Fähigkeiten wirken nicht auf Exile. | https://wiki.bloodontheclocktower.com/Travellers |
| Nacht 1 / Traveller | Anmerkung: Bureaucrat und Thief wachen **jede** Nacht (auch Nacht 1) auf; first_night nennt sie nicht. Hinweis ergänzen „gewählte Traveller (Bureaucrat/Thief) laut Nachtbogen wecken“. | https://wiki.bloodontheclocktower.com/Bureaucrat, https://wiki.bloodontheclocktower.com/Thief |
| Traveller-Hinweis Abstimmen | Anmerkung: „Gunslinger und Thief greifen stärker ins Abstimmen ein“ ist schief – Bureaucrat (3 Stimmen) und Beggar (Stimmmarker nötig) verändern das Abstimmen ebenso; der Gunslinger tötet einen Abstimmenden, statt Stimmen zu ändern. Das Wiki gibt keine Einsteigerempfehlung. | https://wiki.bloodontheclocktower.com/Gunslinger, https://wiki.bloodontheclocktower.com/Beggar |

**Korrektur:** rationale: „Neun informationsstarke Townsfolk“ → „Sieben Inforollen plus Monk und Soldier als Schutz“; Traveller-Zählhinweis bei Scarlet Woman ergänzen.

### tb-16-lange-schatten – **DURCHGEFALLEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung 15er-Kern | 9 TF / 2 OS / 3 MI / 1 DE = 15 ✓ (Basis 15: 9/2/3/1) | https://wiki.bloodontheclocktower.com/Setup |
| Traveller-Angaben | 1 Traveller = 16 − 15 ✓; Pool Scapegoat, Gunslinger, Beggar, Bureaucrat, Thief = offizielle TB-Empfehlung ✓; evil_max 0 bei 1·⅓ ≈ 0.33 (abgerundet) – vertretbar, aber das Wiki meint „etwa ein Drittel der Fälle“ (Häufigkeit), keine Obergrenze. Rolle wählt der Spieler, Gesinnung der Storyteller ✓. | https://wiki.bloodontheclocktower.com/Travellers |
| Drunk | drunk_as empath nicht im Spiel ✓, nicht als Bluff ✓, in Nacht 1 an Empath-Position ✓ | https://wiki.bloodontheclocktower.com/Drunk |
| Virgin-Hinweis | FEHLER: „Die Virgin reagiert nur auf die erste Nominierung durch einen Townsfolk“ – falsch. Die Fähigkeit ist mit der **ersten** Nominierung verbraucht, egal wer nominiert; nur wenn dieser Nominierer Townsfolk ist (oder der Spy so registriert), wird er hingerichtet. Korrektur: „Die erste Nominierung verbraucht die Virgin-Fähigkeit; ist der Nominierer Townsfolk, wird er sofort hingerichtet.“ | https://wiki.bloodontheclocktower.com/Virgin |
| Slayer/Mayor | ✓ | https://wiki.bloodontheclocktower.com/Slayer |
| Bluffs | Monk/Soldier/Librarian (+Butler) nicht im Spiel ✓; Librarian-Bluff mit Recluse begründet ✓ | https://wiki.bloodontheclocktower.com/Recluse |
| Exil-Hinweis | OK („Exil zählt nicht als Hinrichtung“). Empfehlung: Schwelle ergänzen – mindestens die Hälfte **aller** Spieler (auch Tote) muss zustimmen; jeder Traveller höchstens einmal pro Tag; Fähigkeiten wirken nicht auf Exile. | https://wiki.bloodontheclocktower.com/Travellers |
| Nacht 1 / Traveller | Anmerkung: Bureaucrat und Thief wachen **jede** Nacht (auch Nacht 1) auf; first_night nennt sie nicht. Hinweis ergänzen „gewählte Traveller (Bureaucrat/Thief) laut Nachtbogen wecken“. | https://wiki.bloodontheclocktower.com/Bureaucrat, https://wiki.bloodontheclocktower.com/Thief |

**Korrektur:** watch_out Virgin-Satz ersetzen (siehe Zeile Virgin-Hinweis).

### tb-16-baron-und-gaeste – **BESTANDEN MIT ANMERKUNGEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung 15er-Kern | 7 TF / 4 OS / 3 MI / 1 DE = 15 ✓ (Basis 15: 9/2/3/1; Baron +2 OS → 7/4/3/1) | https://wiki.bloodontheclocktower.com/Setup |
| Traveller-Angaben | 1 Traveller = 16 − 15 ✓; Pool Scapegoat, Gunslinger, Beggar, Bureaucrat, Thief = offizielle TB-Empfehlung ✓; evil_max 0 bei 1·⅓ ≈ 0.33 (abgerundet) – vertretbar, aber das Wiki meint „etwa ein Drittel der Fälle“ (Häufigkeit), keine Obergrenze. Rolle wählt der Spieler, Gesinnung der Storyteller ✓. | https://wiki.bloodontheclocktower.com/Travellers |
| Drunk | drunk_as soldier ✓; „nicht vor dem Dämon geschützt“ ✓ | https://wiki.bloodontheclocktower.com/Drunk |
| Saint | „außer er ist vergiftet“ ✓ | https://wiki.bloodontheclocktower.com/Saint |
| Bluffs | Washerwoman/Librarian/Ravenkeeper ✓ | – |
| Sprache | rationale „Saint und einen Drunk“ → „ein Drunk“ | – |
| Exil-Hinweis | OK („Exil zählt nicht als Hinrichtung“). Empfehlung: Schwelle ergänzen – mindestens die Hälfte **aller** Spieler (auch Tote) muss zustimmen; jeder Traveller höchstens einmal pro Tag; Fähigkeiten wirken nicht auf Exile. | https://wiki.bloodontheclocktower.com/Travellers |
| Nacht 1 / Traveller | Anmerkung: Bureaucrat und Thief wachen **jede** Nacht (auch Nacht 1) auf; first_night nennt sie nicht. Hinweis ergänzen „gewählte Traveller (Bureaucrat/Thief) laut Nachtbogen wecken“. | https://wiki.bloodontheclocktower.com/Bureaucrat, https://wiki.bloodontheclocktower.com/Thief |

### Vorschlag für regeldetails.md

- **Virgin:** Die **erste** Nominierung verbraucht die Fähigkeit – egal ob der Nominierer Townsfolk ist; nur ein Townsfolk-Nominierer (oder Spy) wird hingerichtet. Formulierung „reagiert nur auf Townsfolk-Nominierungen“ ist falsch. [Wiki](https://wiki.bloodontheclocktower.com/Virgin)
- **Traveller (16–20):** Scarlet-Woman-Grenze immer mit „(Traveller zählen nicht)“; Exil braucht Zustimmung von mind. der Hälfte **aller** Spieler (auch Tote), ist keine Hinrichtung, Fähigkeiten wirken nicht darauf; Bureaucrat/Thief wachen jede Nacht inkl. Nacht 1. [Travellers](https://wiki.bloodontheclocktower.com/Travellers), [Scarlet Woman](https://wiki.bloodontheclocktower.com/Scarlet_Woman)
- **Böse Traveller:** „etwa ein Drittel der Fälle“ ist eine Häufigkeit, keine harte Obergrenze. [Travellers](https://wiki.bloodontheclocktower.com/Travellers)

## Balance-Kritik

Kennzahlen (`botc score`): Einsteiger z=+1,35 / P22 · Fortgeschritten z=+0,35 / P63 · Experte z=−0,98 / P63.
Hinweis: Die Heuristik ignoriert Traveller vollständig (Anzahl, Pool, `evil_max`) – alle z-Werte gelten für den 15er-Kern.

### tb-16-einsteiger – „Großer Rat, klare Sicht“ – OK
- **Böse optimal:** Spy liest das Grimoire und füttert den Imp mit einem passenden Investigator-Bluff; Poisoner nimmt Nacht 1 den Fortune Teller oder Empath, ab Nacht 2 den, der am lautesten Infos teilt. Imp tötet Undertaker/Empath früh, meidet Soldier und (dank Spy) den Ravenkeeper. Ziel: Finale mit Scarlet Woman als Netz.
- **Gut optimal:** Bis Tag 2 liegen Washerwoman, Librarian, Chef, Empath, Fortune Teller und (nach Hinrichtung) Undertaker vor – sieben Infoquellen gegen eine Giftquelle. Der Recluse ist die einzige echte Verwirrung. Der Dämon fällt realistisch an Tag 3–4; die Scarlet Woman verlängert um einen Tag.
- Gut-lastig, wie für Einsteiger gewollt (TPI-Anker ≈ +1,1). Butler und Recluse sind sanfte Outsider – passend.
- Spy + Ravenkeeper/Soldier entwerten zwei Townsfolk teilweise (Lints greifen); für Neulinge trotzdem vertretbar, weil die Rollen „funktionieren“ und Spaß machen.
- **Traveller:** 1 Traveller, `evil_max: 0` – korrekt, ein einzelner böser Traveller wäre ein Viertel mehr Stimmenmacht für Böse. Pool für Einsteiger zu breit (Thief/Gunslinger) – die Notiz fängt das ab.

### tb-16-lange-schatten – „Lange Schatten“ – OK MIT ANMERKUNGEN
- **Böse optimal:** Der Spy kennt Slayer, Virgin, Mayor und den Drunk-Empath. Imp tötet Undertaker und Fortune Teller, Poisoner sitzt auf dem FT; Spy bluffed Washerwoman/Investigator und „bestätigt“ den Imp. Die Virgin wird von Böse gemieden. Mayor wird nachts nicht angegriffen (Ersatztod wäre unkontrolliert) – er überlebt bis zum Finale, ist dort aber eine Gefahr für Böse.
- **Gut optimal:** Investigator, Washerwoman, Chef in Nacht 1; laufend nur Fortune Teller (giftbar, Recluse-Fehl-Ja) und Undertaker. Der „Empath“ liefert Unsinn. Gut braucht die Virgin-Bestätigung und einen Slayer-Schuss Tag 2–3.
- Heuristik +0,35 ist mir zu freundlich: Spy kennt alle drei „harten“ Werkzeuge (Slayer, Virgin, Mayor) – kein Lint erfasst Spy+Slayer/Mayor. Gefühlt eher ausgeglichen bis leicht böse; für „fortgeschritten“ in Ordnung.
- Gleicher Grundbau wie 18/19/20-Fortgeschritten (Recluse + Drunk-als-Empath + Slayer/Virgin/Mayor) – siehe Block-Bericht.
- **Variationsvorschlag:** `drunk_as: monk` statt Empath (Bluffs dann z. B. empath, soldier, librarian): z=+0,52, P63, validiert – eine Nacht-Schutz-Täuschung statt einer weiteren Info-Täuschung.

### tb-16-baron-und-gaeste – „Der Baron empfängt Gäste“ – OK MIT ANMERKUNGEN
- **Böse optimal:** Baron versteckt sich hinter Outsider-Gerede; Poisoner sitzt auf Empath/FT. Der Imp bluffed Washerwoman/Librarian (bei vier Outsidern viel Stoff). Ziel ist nicht der Saint direkt (ohne Spy unbekannt), sondern Chaos um die drei Outsider-Claims und ein Finale mit Mayor-Unsicherheit.
- **Gut optimal:** Sieben Townsfolk, einer davon Drunk-Soldier → effektiv sechs, davon einer pro Nacht vergiftet. Gut erkennt den Baron über die Outsider-Zahl (drei Outsider-Claims + verdeckter Drunk), der Saint claimt früh hart. Dämonenfund eher Tag 4+, Scarlet Woman zwingt zu einem zweiten Treffer.
- −0,98 passt zu „experte“. In 16er-Runden hat Gut aber mehr Hinrichtungen zur Verfügung als bei 9–12 Spielern – der Baron-Malus wirkt hier eher schwächer, als die Heuristik annimmt.
- Drunk-als-Soldier: Ein Imp-Angriff auf den „Soldier“ enttarnt den Drunk sofort – mutig, aber gut erklärbar.
- **Traveller:** `evil_max: 0` bei einem Traveller richtig.


## Regelprüfung (Runde 2)

Geprüft: Commit 2496677 (`git show HEAD -- setups/`). Validator: 0 Fehler, 1 Warnung (tb-17-bankett, quittiert), sonst nur Hinweise. Neu belegt im Wiki: Travellers, Scarlet Woman, Bureaucrat, Gunslinger. Unveränderte, in Runde 1 bestandene Aussagen nicht erneut geprüft.

### tb-16-einsteiger – **BESTANDEN MIT ANMERKUNGEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Zählangabe (R1-Fehler) | BEHOBEN: „Sieben Inforollen plus Monk und Soldier“ – nachgezählt: Washerwoman, Librarian, Chef, Empath, Fortune Teller, Undertaker, Ravenkeeper = 7 ✓ | Nachgezählt |
| Starpass/Scarlet Woman (R1) | BEHOBEN: „(Traveller zählen nicht)“ ergänzt ✓; Starpass ohne Spielerzahl-Bedingung ✓ | https://wiki.bloodontheclocktower.com/Scarlet_Woman |
| Saint-Bluff | „schreckt vor einer Hinrichtung ab“ ✓ | https://wiki.bloodontheclocktower.com/Saint |
| Traveller-watch_out (neu) | Bureaucrat/Thief wachen jede Nacht inkl. Nacht 1 ✓; Exil: mind. Hälfte aller Spieler (Tote eingeschlossen) ✓, Fähigkeiten wirken nicht ✓, keine Hinrichtung ✓ | https://wiki.bloodontheclocktower.com/Travellers, https://wiki.bloodontheclocktower.com/Bureaucrat |
| Traveller-Notiz (neu) | ANMERKUNG: „jeder verändert Abstimmungen oder Hinrichtungen auf eigene Weise“ trifft auf den Gunslinger nicht zu – er tötet nach der ersten Auszählung einen Abstimmenden, ändert aber weder Stimmen noch Hinrichtung. Vorschlag: „jeder greift auf eigene Weise in Abstimmungen oder Hinrichtungen ein“. | https://wiki.bloodontheclocktower.com/Gunslinger |

### tb-16-lange-schatten – **BESTANDEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 9/2/3/1 + 1 Traveller ✓ | https://wiki.bloodontheclocktower.com/Setup |
| Virgin-Satz (R1-Fehler) | BEHOBEN: „Die erste Nominierung verbraucht die Virgin-Fähigkeit; ist der Nominierende ein Townsfolk (der Spy darf so registrieren), wird er sofort hingerichtet.“ ✓ | https://wiki.bloodontheclocktower.com/Virgin |
| Drunk (neu: monk) | Monk nicht im Spiel ✓, nicht unter Bluffs ✓; Drunk-Eintrag aus Nacht 1 entfernt (Monk erst ab Nacht 2) ✓; „sein Schutz wirkt nie“ ✓ | https://wiki.bloodontheclocktower.com/Drunk, https://wiki.bloodontheclocktower.com/Monk |
| Bluffs (neu) | Empath/Soldier/Librarian (+Butler) nicht im Spiel ✓; „Monk ist die Scheinrolle des Drunk“ ✓ | – |
| Veraltete Sätze | Kein Empath-Rest in rationale/watch_out/tips ✓ | – |
| Traveller-watch_out (neu) | Bureaucrat/Thief wachen jede Nacht inkl. Nacht 1 ✓; Exil: mind. Hälfte aller Spieler (Tote eingeschlossen) ✓, Fähigkeiten wirken nicht ✓, keine Hinrichtung ✓ | https://wiki.bloodontheclocktower.com/Travellers, https://wiki.bloodontheclocktower.com/Bureaucrat |

### tb-16-baron-und-gaeste – **BESTANDEN MIT ANMERKUNGEN**

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Sprache (R1) | „ein Drunk“ ✓ | – |
| Traveller-watch_out (neu) | Bureaucrat/Thief wachen jede Nacht inkl. Nacht 1 ✓; Exil: mind. Hälfte aller Spieler (Tote eingeschlossen) ✓, Fähigkeiten wirken nicht ✓, keine Hinrichtung ✓ | https://wiki.bloodontheclocktower.com/Travellers, https://wiki.bloodontheclocktower.com/Bureaucrat |
| Traveller-Notiz (neu) | ANMERKUNG: Widerspruch – „Böse Traveller nur sparsam“ und „Ein böser Gunslinger oder Thief …“ neben „alle gut halten“ und evil_max 0. Regelkonform, aber Satz zu bösen Travellern streichen oder auf „falls doch böse“ umformulieren. | https://wiki.bloodontheclocktower.com/Travellers |
