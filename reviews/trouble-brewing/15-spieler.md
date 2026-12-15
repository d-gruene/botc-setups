# Prüfbericht Trouble Brewing – 15 Spieler

## Regelprüfung

Prüfer: regel-pruefer · Validator: `0 Fehler`, 1 Warnung (P-COMPLEXITY, V3, begründet quittiert); Hints `tb-drunk-poisoner` (alle), `tb-spy-ravenkeeper` (V1, V2) · Basis 15 Spieler: 9 TF / 2 O / 3 M / 1 D.

### tb-15-einsteiger – BESTANDEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 9/2/3/1 = 15; „Neun Townsfolk“ stimmt | [Setup](https://wiki.bloodontheclocktower.com/Setup) |
| Drunk-Scheinrolle | Investigator, nicht im Spiel, nicht als Bluff | [Drunk](https://wiki.bloodontheclocktower.com/Drunk) |
| Bluffs | Mayor, Saint, Recluse – nicht im Spiel, Outsider-Bluffs begründet | – |
| Nacht 1 | Poisoner → WW → Librarian → Drunk(Inv) → Chef → Empath → FT → Butler → Spy ✓ | regeldetails.md |
| Butler, Spy, Starpass | korrekt | [Spy](https://wiki.bloodontheclocktower.com/Spy), [Scarlet Woman](https://wiki.bloodontheclocktower.com/Scarlet_Woman) |

### tb-15-wachsame-stadt – BESTANDEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 9/2/3/1 = 15 | Setup |
| Drunk-Scheinrolle | Investigator, nicht im Spiel, nicht als Bluff | Drunk |
| Bluffs | Empath, Fortune Teller, Mayor (+Butler) | – |
| Nacht 1 | Poisoner → WW → Librarian → Drunk(Inv) → Chef → Spy ✓ | regeldetails.md |
| Slayer verbraucht, Slayer auf Recluse, Virgin + Spy | korrekt | [Slayer](https://wiki.bloodontheclocktower.com/Slayer), [Recluse](https://wiki.bloodontheclocktower.com/Recluse) |

### tb-15-baron-gala – BESTANDEN MIT ANMERKUNGEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Baron: 9→7 TF, 2→4 O → 7/4/3/1 = 15 ✓ | [Baron](https://wiki.bloodontheclocktower.com/Baron) |
| Drunk-Scheinrolle | Washerwoman, nicht im Spiel, nicht als Bluff | Drunk |
| Bluffs | Librarian, Monk, Ravenkeeper (+Soldier) | – |
| Nacht 1 | Poisoner → Drunk(WW) → Investigator → Chef → Empath → FT → Butler ✓ | regeldetails.md |
| Saint (vergiftet), Mayor, Butler | korrekt | [Saint](https://wiki.bloodontheclocktower.com/Saint) |
| P-COMPLEXITY-Quittung | ehrlich und inhaltlich begründet | – |
| rationale | „Der Baron bringt alle vier Outsider ins Spiel“ – ungenau: der Baron fügt zwei hinzu, zwei sind bei 15 Spielern ohnehin vorgesehen. | Baron |

Korrektur (empfohlen): „Mit dem Baron (+2) sind alle vier Outsider im Spiel: …“

## Balance-Kritik

Werkzeug: `python -m botc score` (Kalibrierung 15 Spieler: Mittel −0,75, SD 3,05). Tauschvorschläge an Kopien in `/tmp` durchgerechnet.

### tb-15-einsteiger (z +1,07, P14) – OK
- **Böse optimal:** Spy macht dem Imp einen Mayor- oder Saint-Bluff stimmig; Poisoner auf Empath/FT; Imp meidet den Ravenkeeper. Drunk-Investigator zeigt womöglich einen Guten als Minion.
- **Gut optimal:** Acht echte Infos/Schutz (Washerwoman, Librarian, Chef, Empath, FT, Undertaker, Monk, Ravenkeeper) – bei 15 Spielern trägt das auch lange Tage.
- Gut-lastig, aber im Einsteiger-Profil und nahe am TPI-Anker (+1,1). Passt.
- Saint-Bluff für den Imp ist für Einsteiger-Böse eine sehr starke, einfache Rettung – im Storyteller-Text erwähnen.

### tb-15-wachsame-stadt (z +0,08, P53) – ÜBERARBEITEN
- **Böse optimal:** Poisoner + Spy + Scarlet Woman + Drunk + Recluse = fünf Fehlinformations-/Sicherheitsquellen. Spy kennt Slayer, Virgin, Monk, Ravenkeeper; Imp blufft Empath/FT mit Spy-Zahlen und ist dafür kaum angreifbar, weil Gut keine echte laufende Info hat.
- **Gut optimal:** Washerwoman, Librarian, Chef, Drunk-Investigator (falsch) an Tag 1; danach nur Undertaker. Fortschritt nur über Slayer-Schuss und Virgin-Test.
- Dritte Wiederholung des Musters „keine laufende Info + Poisoner + Spy + Slayer“ (12-schattenspiel, 14-schuss-im-nebel); als **fortgeschritten** deutlich härter als die Zahl suggeriert und härter als 14-schuss-im-nebel (experte). Gleiches böses Team wie 15-einsteiger, gleiche Drunk-Scheinrolle (Investigator) wie 15-einsteiger.
- **Tausch:** Washerwoman → Empath ergibt z **+0,41**, P53 (im Profil); Washerwoman wird freier Bluff. Zusätzlich `drunk_as: fortuneteller` statt Investigator (dann Soldier → Empath, z **+0,25**) würde die Scheinrolle von 15-einsteiger unterscheiden – dann aber FT als Bluff streichen.

### tb-15-baron-gala (z −1,06, P53, P-COMPLEXITY quittiert) – OK MIT ANMERKUNGEN
- **Böse optimal:** Imp blufft Librarian (bei vier Outsidern glaubwürdig) und lenkt Verdacht auf den Saint, sobald der sich zu erkennen gibt; Poisoner auf Empath/FT. Ohne Spy kennt Böse den Saint aber **nicht** – Saint-Druck geht nur über Claims.
- **Gut optimal:** Investigator, Chef, Empath, FT, Undertaker, Virgin – sechs echte Infos, Mayor als Finale. Gut muss vor allem die Hinrichtung des Saint vermeiden.
- Meiner Einschätzung nach ausgeglichen bis leicht böse, nicht „deutlich böse“: Der Saint-Risikowert (−3) gilt unabhängig davon, ob Böse den Saint kennt.
- **Quittierung P-COMPLEXITY:** im Ergebnis vertretbar, die Begründung trägt aber nicht. (1) „Die Heuristik wertet Outsider als einfach“ stimmt so nicht: Outsider haben Komplexität 1–2, genau wie Townsfolk (1, Mayor 2) – der Baron-Tausch ist komplexitätsneutral; das Perzentil sinkt, weil Baron (1) statt Spy (2) gewählt ist. (2) „Verlangt vom Storyteller deutlich mehr“: Ohne Spy entfällt das Grimoire-Zeigen und die Registrierungsentscheidungen des Spy; Saint und Butler kosten den Storyteller wenig. Die Storyteller-Last liegt etwa auf dem Niveau von 15-wachsame-stadt (ebenfalls P53). Tragfähig ist ein anderes Argument: **Spieler**-Komplexität – Outsider-Zählung nach Baron, Saint-Gefahr, Butler-Stimmen, falsche Washerwoman. Bitte die Begründung so umformulieren.
- Geprüfte Alternative, um die Warnung zu vermeiden: Scarlet Woman → Spy ergibt P89, aber z **−1,56** (außerhalb Experte-Profil) und Warnung `tb-spy-saint` – nicht empfehlenswert.

### Feedback zur Heuristik
- Komplexität unterscheidet 15-wachsame-stadt und 15-baron-gala nicht (beide P53), obwohl das Spielgefühl für Spieler sehr verschieden ist. Vorschlag: Zuschlag je Outsider über der Basiszahl (z. B. +0,5) oder Baron-Komplexität abhängig von der Spielerzahl.
- Saint-Risiko ohne Spy überschätzt (s. o.); mit `tb-spy-saint` wäre eine Basis von −2 und −2,5 Verschiebung mit Spy konsistenter.

## Regelprüfung (Runde 2)

Prüfer: regel-pruefer · Basis: `git show HEAD -- setups/` (5cb0c00) · Validator `python3 -m botc validate ../setups/trouble-brewing -v`: 0 Fehler, 0 Warnungen, nur Hints. Die P-COMPLEXITY-Warnung (V3) tritt nicht mehr auf; die Quittierung wurde folgerichtig entfernt.

### tb-15-einsteiger – unverändert (nur Metriken) – BESTANDEN

### tb-15-wachsame-stadt (Washerwoman → Empath) – DURCHGEFALLEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 9 TF / 2 O / 3 M / 1 D = 15 | [Setup](https://wiki.bloodontheclocktower.com/Setup) |
| Drunk-Scheinrolle | Investigator – nicht im Spiel, nicht als Bluff | [Drunk](https://wiki.bloodontheclocktower.com/Drunk) |
| Bluffs | Washerwoman, Fortune Teller, Mayor (+Butler) – nicht im Spiel | – |
| Nacht 1 | Poisoner → Librarian → Drunk(Inv) → Chef → Empath → Spy ✓ (Washerwoman entfernt) | regeldetails.md |
| rationale | „Der Empath ist die einzige Rolle mit laufender Dämon-Information“ – vertretbar (Undertaker ist hinrichtungsabhängig) | – |
| bluffs.notes | **Fehler:** „Fortune Teller ein anspruchsvoller Bluff (der Spy kennt den Red Herring)“. Ohne Fortune Teller im Spiel gibt es keinen Red Herring – er ist Teil der Fortune-Teller-Fähigkeit und wird mit deren Reminder-Token markiert. | [Fortune Teller](https://wiki.bloodontheclocktower.com/Fortune_Teller) |

Korrektur: „Fortune Teller ist ein anspruchsvoller Bluff – der Spy kennt das Grimoire und hilft dem Imp, stimmige Ja/Nein-Ergebnisse zu erfinden.“

### tb-15-baron-gala – BESTANDEN MIT ANMERKUNGEN
| Befund Runde 1 | Ergebnis | Beleg |
|---|---|---|
| „Der Baron bringt alle vier Outsider“ | behoben: „Mit dem Baron (+2) sind alle vier Outsider im Spiel“; 7/4/3/1 = 15 ✓ | [Baron](https://wiki.bloodontheclocktower.com/Baron) |

Anmerkung (Grammatik): „… Butler, Recluse, Saint und einen Drunk“ → „… und ein Drunk“.

### Vorschlag für regeldetails.md
- **Red Herring:** existiert nur, wenn ein echter Fortune Teller im Spiel ist (Teil seiner Fähigkeit). Bei einem Fortune-Teller-Bluff oder einem Drunk-FT nicht „Red Herring“ als Argument verwenden; beim Drunk-FT legt der Storyteller ihn zwar zur Tarnung fest, er hat aber keine Wirkung. [Fortune Teller](https://wiki.bloodontheclocktower.com/Fortune_Teller)
