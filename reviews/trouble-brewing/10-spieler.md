# Prüfbericht Trouble Brewing – 10 Spieler

## Balance-Kritik

Kennzahlen (`python3 -m botc score`, Branch `setups/trouble-brewing/06-10`, committete Gewichte): Einsteiger z=+1,12 / P22, Baron und Spion z=−0,75 / P62, Showdown z=+0,69 / P93. `validate`: 0 Fehler, 0 Warnungen, Hinweis `tb-spy-ravenkeeper` bei Baron und Spion und bei Showdown.
Hinweis: Mit einer zwischenzeitlich im Arbeitsbaum gesehenen, **nicht committeten** Gewichtsänderung (Baron `power 1 → 3`) läge Baron und Spion bei z=−1,23 und damit außerhalb des Profils „fortgeschritten“.

Rahmen bei 10 Spielern: 7/0/2/1, vier Hinrichtungen bis zum Finale, Minion- und Dämon-Info.

### tb-10-einsteiger – Volle Information – **OK MIT ANMERKUNGEN**
- **Gut optimal:** Sechs Inforollen plus Monk, dazu Empath und FT jede Nacht. Selbst wenn der Poisoner jede Nacht eine Quelle verfälscht, widersprechen die anderen. Der Imp wird bis Tag 3 meist eingegrenzt.
- **Böse optimal:** Der Poisoner vergiftet den FT oder Empath, die SW fängt den ersten Imp-Tod auf, und der Imp blufft Investigator und zeigt dabei auf den eigenen Poisoner, um Vertrauen zu gewinnen. Zwei Minions mit einem echten Sicherheitsnetz: Das ist für Einsteiger fair.
- **Librarian bei 0 Outsidern** ist wie bei 07 eine fast leere Rolle.
- **Abwechslung:** Diese Variante ist die Einsteigervariante von 07 plus Washerwoman, Undertaker und Poisoner. Alle Rollen von 07-einsteiger kommen hier wieder vor, und Chef + Empath + FT + Monk + SW stehen auch in 09. Bei drei Einsteiger-Varianten in Folge (07, 09, 10) sieht die Gruppe denselben Kern.
- **Tauschvorschlag:** **Librarian → Investigator, Empath → Virgin**, Bluffs `[ravenkeeper, soldier, empath]` + `librarian` als Alternative: z=+0,84, P22, im Profil. Der Investigator zeigt bei zwei Minions einen von beiden. Die Virgin bringt den Bestätigungs-Moment, und es gibt eine Einsteigervariante ohne Empath. Wenn nur ein Tausch gewünscht ist: Librarian → Virgin (z=+1,12 unverändert).

### tb-10-baron-und-spion – Baron und Spion – **ÜBERARBEITEN**
- **Gut optimal:** Echte Info liefern nur Investigator (zeigt Baron, Spy oder den als Minion registrierenden Recluse), Empath und Undertaker. Der Drunk-Chef liefert eine falsche Zahl. Gut weiß nicht, wie viele Outsider es gibt, denn es gibt keinen Librarian.
- **Böse optimal:** Drei Böse mit Minion-Info, und der Spy sieht alles. Er nennt dem Imp Empath und Undertaker als Ziele und warnt vor dem Ravenkeeper. Der Imp claimt **Saint** (empfohlener Bluff). Da Gut die Outsider-Zahl nicht prüfen kann und echte Outsider (Recluse, Drunk-„Chef“) nicht widersprechen, ist der Saint-Claim fast unangreifbar. Der Imp ist damit faktisch vor Hinrichtung geschützt.
- **Tote Rollen:** Ravenkeeper (der Spy kennt ihn, Imp meidet ihn), Virgin (der Spy nominiert sie nie) und der Drunk. Von sieben guten Spielern haben effektiv drei eine wirksame Fähigkeit.
- z=−0,75 liegt genau auf der Profilgrenze. Mein Urteil: **deutlich böse-lastig**, eher −1,2. Das deckt sich mit der neueren Baron-Gewichtung.
- **Tauschvorschlag (geprüft):** **Ravenkeeper → Librarian**, Bluff-Alternative `librarian` durch `soldier` ersetzen: z=−0,61, P62, kein `tb-spy-ravenkeeper` mehr. Mit Baron `power 3` (Arbeitsbaum): z=−1,08, das wäre dann erneut zu prüfen. Der Librarian kann Recluse oder Drunk zeigen und damit die zwei Outsider, also den Baron, aufdecken. Der Saint-Bluff des Imp wird damit angreifbar.
  - Stärkere Alternative: **Ravenkeeper → Fortune Teller** (z=−0,32), dann FT-Häufung im Block beachten.

### tb-10-showdown – Showdown in Ravenswood – **ÜBERARBEITEN**
- **Gut optimal:** Washerwoman und Chef geben Nacht-1-Info. Der FT ist die einzige laufende Quelle. Gut muss am Tag 1 mit FT-Info einen Slayer-Schuss wagen, solange der Poisoner den Slayer noch nicht kennt (der Poisoner wacht in Nacht 1 vor dem Spy auf und vergiftet blind).
- **Böse optimal:** Ab Tag 1 kennt Böse über den Spy alle Rollen. Ab Nacht 2: Poisoner auf den Slayer (falls er noch nicht geschossen hat), Imp tötet den FT. Soldier und Ravenkeeper werden gemieden, sind also wirkungslos. Den Mayor greift der Imp nicht an. Böse treibt ihn stattdessen tagsüber in die Hinrichtung. Danach hat Gut ab Nacht 2 **keine** laufende Info mehr gegen drei Böse, von denen einer als gut registrieren kann.
- **Die Zahl liegt falsch herum.** Die Heuristik rechnet Slayer, Mayor, Soldier und Ravenkeeper je mit 2. Der Spy entwertet aber genau diese Rollen, und der Poisoner schaltet den Slayer gezielt ab. Ich sehe die Variante bei leicht böse-lastig (≈ −0,5), nicht bei +0,69.
- Gleiche Schwäche, die in Runde 1 bei tb-09-spion zu ÜBERARBEITEN führte: Spy gegen Rollen, die vom Unwissen von Böse leben.
- **Tauschvorschlag (geprüft):** **Soldier → Undertaker** und **Ravenkeeper → Virgin**, Bluffs `[empath, monk, investigator]` + `soldier`: z=+0,84, P93, im Profil, kein Spy-Hinweis mehr. Gut bekommt eine zweite laufende Info (der Spy kann sich beim Undertaker als gut registrieren, Imp und Poisoner nicht), und die Virgin kann einen Townsfolk bestätigen. Nur Soldier → Undertaker: z=+0,69, Hinweis `tb-spy-ravenkeeper` bleibt.
  - Nicht empfohlen: Ravenkeeper → Empath (z=+1,12, `P-BALANCE` für experte).

### Feedback zur Heuristik
1. **Spy × Slayer bei gleichzeitigem Poisoner:** Der Spy findet den Slayer, der Poisoner neutralisiert ihn. Vorschlag: Lint `tb-spy-poisoner-slayer` (all: spy, poisoner, slayer; shift −1,0).
2. **Spy × Mayor/Soldier:** wie in 08 beschrieben (`tb-spy-soldier`). Beim Mayor eher ein Hinweis.
3. **Saint-Bluff ohne Librarian bei Baron:** Wenn Baron im Spiel ist und kein Librarian, ist ein Outsider-Bluff des Dämons kaum prüfbar. Vorschlag: Hinweis-Lint mit shift −0,5.

## Regelprüfung

Geprüft am 2026-12-15 durch `regel-pruefer`, Stand Commit 2f7b9a5. Quellen: offizielles Wiki, Seiten Imp, Scarlet_Woman, Librarian, Baron, Drunk, Spy, Recluse, Virgin, Slayer, Mayor, Poisoner, Fortune_Teller, Chef, Washerwoman. Nacht 1 mit `nightorder` abgeglichen.

`validate -v`: 0 Fehler, 0 Warnungen. Hinweis `tb-spy-ravenkeeper` bei tb-10-baron-und-spion und tb-10-showdown, der nicht quittiert werden muss.

Basisverteilung für 10 Spieler: 7 Townsfolk / 0 Outsider / 2 Minions / 1 Demon. 0 Traveller.

### tb-10-einsteiger – Volle Information

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7/0/2/1 (washerwoman, librarian, chef, empath, fortuneteller, undertaker, monk / – / scarletwoman, poisoner / imp): korrekt | player-counts.yaml |
| Bluffs ravenkeeper, soldier, investigator (+ virgin) | nicht im Spiel: korrekt | – |
| rationale „Sieben Townsfolk, davon **fünf** mit Informationen und ein Monk“ | **FEHLER** (Faktenfehler): Es sind **sechs** Inforollen (Washerwoman, Librarian, Chef, Empath, Fortune Teller, Undertaker), 6 + 1 = 7. | `characters` |
| rationale „die Scarlet Woman fängt den ersten Imp-Tod auf“ | Anmerkung: nur bei mindestens 5 Lebenden unmittelbar vor dem Tod | Wiki Scarlet Woman |
| first_night: Minion-/Dämon-Info → Poisoner → Washerwoman → Librarian → Chef → Empath → FT | korrekt | nightorder |
| watch_out Minion-Info, Librarian „0“ außer vergiftet | korrekt | Wiki Librarian |
| watch_out Starpass: Storyteller wählt den Minion; bei ≥5 Lebenden die SW | korrekt | Wiki Imp; Wiki Scarlet Woman („If five or more players are alive when the Imp kills themself at night, the Scarlet Woman must become the new Imp.“) |
| acknowledged_lints `[]` | korrekt | validate |

**Urteil: BESTANDEN MIT ANMERKUNGEN.** Korrektur in `rationale`: „davon fünf mit Informationen“ → „davon sechs mit Informationen“. Optional: „fängt den ersten Imp-Tod auf, solange mindestens fünf Spieler leben“.

### tb-10-baron-und-spion – Baron und Spion

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Basis 7/0/2/1, Baron +2 Outsider → 5/2/2/1 (investigator, empath, undertaker, ravenkeeper, virgin / recluse, drunk / baron, spy / imp): korrekt | Wiki Baron („[+2 Outsiders]“) |
| Drunk zählt als Outsider für den Baron | korrekt | Wiki Baron, Drunk |
| `drunk_as: chef` | nicht im Spiel, kein Bluff: korrekt | Wiki Drunk |
| Bluffs washerwoman, monk, saint (+ librarian) | nicht im Spiel, gut. Der Outsider-Bluff Saint ist mit dem Baron begründet: zulässig | – |
| rationale: normal 0 Outsider, Baron bringt zwei, nur fünf Townsfolk | korrekt | Wiki Baron |
| first_night: Minion-/Dämon-Info → Investigator → Drunk (als Chef) → Empath → Spy | korrekt, Baron wacht nicht auf | nightorder |
| watch_out Baron, Drunk, Virgin/Spy | korrekt | Wiki Baron, Drunk, Virgin |
| watch_out „Der Spy kennt den Ravenkeeper; der Imp wird ihn nachts eher meiden.“ | Anmerkung: Spielertaktik, keine Regel oder Leitung. Gehört laut regeldetails.md in `rationale`. | knowledge/regeldetails.md |
| acknowledged_lints `[]` | korrekt (nur Hinweis) | validate |

**Urteil: BESTANDEN MIT ANMERKUNGEN.** Taktik-Hinweis aus `watch_out` in die `rationale` verschieben.

### tb-10-showdown – Showdown in Ravenswood

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7/0/2/1 (washerwoman, chef, fortuneteller, slayer, mayor, soldier, ravenkeeper / – / poisoner, spy / imp): korrekt | player-counts.yaml |
| Bluffs empath, undertaker, monk (+ investigator) | nicht im Spiel: korrekt | – |
| rationale: Spy kennt den Slayer, Poisoner entschärft ihn | korrekt | Wiki Spy, Slayer |
| first_night: Minion-/Dämon-Info → Poisoner → Washerwoman → Chef → FT → Spy | korrekt | nightorder |
| watch_out Slayer vergiftet, Mayor | korrekt | Wiki Slayer, Mayor |
| watch_out „Der Spy darf für **Fortune Teller** und Chef als gut registrieren.“ | Ungenau: Für den Chef ist das richtig. Für den Fortune Teller ist es gegenstandslos, weil er nur nach Dämon fragt und der Spy nie als Dämon registriert. Es fehlt die relevante Washerwoman, für die der Spy als Townsfolk registrieren darf. | Wiki Spy, Fortune Teller, Chef, Washerwoman („Beware of the Spy! They may register as a Townsfolk“) |
| watch_out Spy kennt Ravenkeeper | Anmerkung: Spielertaktik (siehe oben) | regeldetails.md |
| acknowledged_lints `[]` | korrekt (nur Hinweis) | validate |

**Urteil: BESTANDEN MIT ANMERKUNGEN.** Korrektur: „Der Spy darf für den Chef als gut und für die Washerwoman als Townsfolk registrieren (für den Fortune Teller ohne Wirkung, er registriert nie als Dämon).“

## Regelprüfung (Runde 2)

Geprüft am 2026-12-15 durch `regel-pruefer`, Stand Commit d3ea0be. Quellen: offizielles Wiki, Seiten Spy, Recluse, Virgin, Undertaker, Librarian, Fortune_Teller, Drunk, Baron, Scarlet_Woman.

`validate -v`: 0 Fehler, 0 Warnungen, 0 Hinweise. Der Hinweis `tb-spy-ravenkeeper` aus Runde 1 tritt nicht mehr auf, weil der Ravenkeeper aus beiden Spy-Beuteln entfernt wurde. Nacht 1 entspricht `nightorder`.

### tb-10-einsteiger – Volle Information

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Korrektur Runde 1 (Zählung) | umgesetzt: „sechs mit Informationen“ – nachgezählt: Washerwoman, Librarian, Chef, Empath, Fortune Teller, Undertaker = 6, plus Monk = 7 | `characters` |
| Korrektur Runde 1 (SW-Bedingung) | umgesetzt: „solange vorher mindestens fünf Spieler leben“ | Wiki Scarlet Woman |

**Urteil: BESTANDEN.**

### tb-10-showdown – Showdown in Ravenswood (Soldier/Ravenkeeper → Undertaker/Virgin, jetzt fortgeschritten)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7/0/2/1 (washerwoman, chef, fortuneteller, undertaker, virgin, slayer, mayor / – / poisoner, spy / imp): korrekt | player-counts.yaml |
| Bluffs empath, monk, soldier (+ ravenkeeper) | nicht im Spiel, gut: korrekt | – |
| Korrektur Runde 1 (Spy für FT/Chef) | umgesetzt: Chef als gut, Washerwoman als Townsfolk, kein FT mehr | Wiki Spy |
| Korrektur Runde 1 (Taktik-Zeile Ravenkeeper) | entfernt | regeldetails.md |
| watch_out (neu) Virgin/Spy, Undertaker nur nach Hinrichtung | korrekt | Wiki Virgin, Spy, Undertaker |
| rationale: Spy kennt den Slayer, Poisoner entschärft ihn | korrekt (vergifteter Slayer verbraucht die Fähigkeit) | Wiki Slayer, Spy |

**Urteil: BESTANDEN.**

### tb-10-baron-und-spion – Baron und Spion (Ravenkeeper/Virgin → Librarian/Fortune Teller, jetzt experte)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Basis 7/0/2/1, Baron +2 Outsider → 5/2/2/1 (investigator, librarian, empath, fortuneteller, undertaker / recluse, drunk / baron, spy / imp): korrekt | Wiki Baron |
| `drunk_as: chef` | nicht im Spiel, kein Bluff: korrekt | Wiki Drunk |
| Bluffs washerwoman, monk, saint (+ soldier) | nicht im Spiel. Der Saint-Bluff ist mit dem Baron begründet: zulässig | – |
| Korrektur Runde 1 (Taktik-Zeile Ravenkeeper) | entfällt, Ravenkeeper nicht mehr im Spiel | – |
| first_night: … Librarian → Investigator → Drunk (als Chef) → Empath → FT → Spy | korrekt | nightorder |
| watch_out (neu): Spy für Librarian als Outsider, Recluse für FT als Dämon | korrekt | Wiki Spy, Recluse, Fortune Teller |
| rationale „fünf echte Townsfolk“; „Empath, Fortune Teller und Undertaker sind die laufenden Quellen“ | korrekt (nachgezählt) | `characters` |
| rationale „der Librarian kann einen Outsider-Bluff des Imp **prüfen**“ | Anmerkung: zu stark. Der Librarian lernt nur, dass einer von zwei Spielern eine bestimmte Outsider-Rolle hat. Einen Saint-Claim widerlegt er nur zufällig, und der Spy darf für ihn als Outsider registrieren. | Wiki Librarian, Spy |

**Urteil: BESTANDEN MIT ANMERKUNGEN.** „kann einen Outsider-Bluff des Imp prüfen“ → „kann Hinweise auf echte Outsider liefern und einen Outsider-Bluff des Imp unter Druck setzen“.

## Regelprüfung (Runde 3)

Geprüft: nur die Änderungen aus Commit 3d1969b. `python3 -m botc validate ../setups/trouble-brewing -v`: 0 Fehler, 0 Warnungen.

### tb-10-showdown – Showdown in Ravenswood (Mayor → Monk)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7/0/2/1 (washerwoman, chef, fortuneteller, undertaker, monk, virgin, slayer / – / poisoner, spy / imp): korrekt | player-counts.yaml |
| Bluffs empath, mayor, soldier (+ ravenkeeper) | nicht im Spiel, alle gut: korrekt. Der Monk wurde aus den Bluffs entfernt. | – |
| first_night | korrekt: Der Monk wacht in Nacht 1 nicht auf und fehlt dort zu Recht | Wiki Monk („Each night*“) |
| watch_out „Der Monk schützt ab Nacht 2 und kann sich nicht selbst wählen.“ | korrekt | Wiki Monk |
| Mayor-Zeile aus watch_out entfernt | korrekt | – |
| rationale (neu) | korrekt | Wiki Slayer, Virgin, Monk |
| **tips: „Mayor-Umleitungen und Gift so verteilen, dass das Spiel bis zum Finale offen bleibt.“** | **FEHLER.** Der Mayor ist nicht mehr im Spiel, also gibt es keine Mayor-Umleitungen. Außerdem wählt der Poisoner-Spieler das Giftziel, nicht der Storyteller. Siehe regeldetails.md (Poisoner, Hinweise nur für Rollen im Spiel, Tipps steuern nur Storyteller-Entscheidungen). | Wiki Poisoner, regeldetails.md |
| sources | Anmerkung: Monk-Seite fehlt (optional ergänzen) | – |

**Urteil: DURCHGEFALLEN.** Die Zeile durch z. B. „Bei vergifteten Infos (Washerwoman, Chef, Fortune Teller, Undertaker) glaubwürdige falsche Infos geben, damit das Spiel bis zum Finale offen bleibt.“ ersetzen. Optional `https://wiki.bloodontheclocktower.com/Monk` als Quelle ergänzen.

### tb-10-baron-und-spion – Librarian-Satz

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| rationale „der Librarian kann Hinweise auf echte Outsider liefern und einen Outsider-Bluff des Imp unter Druck setzen“ | korrekt, die Anmerkung aus Runde 2 ist umgesetzt. Der Librarian lernt einmalig, dass einer von zwei Spielern eine bestimmte Outsider-Rolle hat. | Wiki Librarian |

**Urteil: BESTANDEN.**


---

# Ergänzung 2026-12-15: drei weitere Varianten (Runde 1)

## Balance-Kritik (Ergänzung: neue Varianten)

Kennzahlen: `cd tools && python -m botc score ../setups/trouble-brewing/10-spieler.yaml`

### tb-10-minion-jagd (einsteiger) – z = +0,70, P50
- **Gut optimal:** Investigator, Chef, Empath und Fortune Teller decken in Nacht 1 vier Spieler oder Paare ab. Mit zwei Minions unter zehn Spielern hat Gut bis Tag 2 meist einen Minion sicher und einen Imp-Kandidatenkreis über den Fortune Teller. Ein Gift pro Nacht stört, kippt das Spiel aber nicht.
- **Böse optimal:** Poisoner in Nacht 1 auf den Investigator (falsches Paar). Der Imp blufft Librarian („0 Outsider“ ist unwiderlegbar, aber für Gut auch nutzlos und deshalb leicht verdächtig) oder Undertaker. Die Scarlet Woman fängt die erste Imp-Hinrichtung ab. Gut-lastig, für eine Lernrunde passend.
- **Mayor in allen drei neuen 10er-Varianten** (minion-jagd, kopfgeld, doppelt-benebelt). Das ist zu viel Wiederholung innerhalb einer Spielerzahl. Für Einsteiger ist der Mayor außerdem die schwierigste Storyteller-Entscheidung (Umleitung) und der einzige Grund für P50 statt einer niedrigen Komplexität.
- Gegenüber tb-10-einsteiger ausreichend eigenständig (Jaccard 0,38), aber fast deckungsgleich mit tb-11-einsteiger (Jaccard 0,58: Empath, Fortune Teller, Investigator, Poisoner, Ravenkeeper, Scarlet Woman, Virgin).
- **Korrektur:** Mayor gegen Soldier tauschen. Probeweise bewertet: z = +0,70 (unverändert), P13 statt P50. Der Soldier ist im Block die seltenste Rolle (6 von 36), die Storyteller-Last sinkt, und das Mayor-Übergewicht bei 10 verschwindet. Folgen: Soldier aus bluffs.alternatives nehmen (z. B. durch Mayor ersetzen), Begründungssatz „der Mayor gibt dem Endspiel ein Ziel“ und die Mayor-Hinweise in watch_out/tips entfernen.
- **Urteil: ÜBERARBEITEN**

### tb-10-kopfgeld (fortgeschritten) – z = +0,70, P50
- **Böse optimal:** Der Spy liest in Nacht 1 Slayer, Mayor und Ravenkeeper aus dem Grimoire. Ist der Slayer bis Nacht 2 nicht öffentlich geschossen, tötet ihn der Imp. Der Imp meidet Mayor und Ravenkeeper. Der Spy liefert dem Imp eine stimmige Chef-Zahl. Die Scarlet Woman fängt einen Slayer-Treffer ab, solange mindestens fünf Spieler leben.
- **Gut optimal:** Washerwoman, Investigator und Empath geben einen klaren Start. Der Slayer sollte an Tag 1 schießen, bevor der Spy ihn ausliefert. Ein Treffer macht die Scarlet Woman zum Imp, ab dann tragen Undertaker und Mayor. Ich halte das für ausgeglichen bis leicht gut, wie die Heuristik.
- **Spy ohne Partner:** Ohne Recluse, Drunk oder Poisoner muss der Spy alles selbst erbluffen (Hinweis tb-spy-no-misdirect). Der Spy-Ravenkeeper-Effekt (Hinweis) macht den Ravenkeeper praktisch wirkungslos. Gut hat also faktisch eine Rolle weniger.
- **Wiederholung im Block:** Das Konzept und die Kernrollen (Washerwoman, Undertaker, Ravenkeeper, Slayer, Scarlet Woman, „Zeitpunkt des Schusses“) entsprechen tb-08-letzte-kugel. Dazu kommt das dritte Mal Mayor bei 10. Innerhalb der 10er ist die Variante eigenständig (Jaccard 0,29 zu tb-10-showdown).
- Ein Probetausch Ravenkeeper gegen Monk ergibt z = +0,85 und liegt über dem Profil fortgeschritten. Deshalb ist das kein Vorschlag. Die Nähe zu tb-08-letzte-kugel sollte dann wenigstens in der Begründung offen benannt und das Spielgefühl abgegrenzt werden: hier viel Start-Info und Spy-Wissen, dort Info-Armut.
- **Urteil: OK MIT ANMERKUNGEN**

### tb-10-doppelt-benebelt (experte) – z = −1,06, P86
- **Böse optimal:** Der Baron erzeugt zwei Outsider, sichtbar ist davon nur der Butler, denn der Drunk hält sich für den Slayer. Der empfohlene Saint-Bluff des Imp passt damit exakt zur Outsider-Zahl und ist ohne Librarian nicht zu widerlegen. Das ist ein sehr starker Zug, der Gut von der richtigen Hinrichtung abhält. Der Poisoner arbeitet nachts auf Empath und Fortune Teller.
- **Gut optimal:** Empath, Fortune Teller und Undertaker sind die einzigen laufenden Infos. Die Virgin kann einen Townsfolk bestätigen, der Mayor gibt ein Finale. Der „Slayer“-Schuss scheitert immer und entlastet dabei sein Ziel fälschlich. Die Heuristik (deutlich böse) halte ich für zutreffend, eher noch zu mild wegen des Saint-Bluffs.
- **Drunk-als-Slayer zum dritten Mal in benachbarten Spielerzahlen:** auch in tb-11-barons-gefolge und tb-12-heilige-trunkenheit. Drunk-als-Washerwoman kommt im ganzen Block nie vor.
- Empfehlung: `drunk_as: washerwoman` (probeweise unverändert z = −1,06, P86). Der Drunk liefert dann eine falsche Nacht-1-Info statt eines leeren Schusses, und das passt besser zum Titel „doppelt benebelt“ (zwei Störquellen auf Infos). Bluff-Hinweis „Slayer ist Scheinrolle“ entsprechend ändern. Slayer wäre dann ein frecher Alternativ-Bluff.
- Der Mayor zum dritten Mal bei 10 (siehe oben). Bei Umsetzung der Korrektur an tb-10-minion-jagd wird das ausreichend entschärft.
- **Urteil: OK MIT ANMERKUNGEN**

### Feedback zur Heuristik
- Drunk-Störwert = 1 + (Wert der Scheinrolle)/2. Für den Slayer (utility 2) ergibt das 2, obwohl ein Drunk-Slayer kaum Info verfälscht. Er nimmt Gut nur eine Waffe weg und erzeugt höchstens eine falsche Entlastung. Für den Saint-Bluff in Baron-Beuteln ohne Librarian gibt es keine Lint. Das ist ein reales, nicht abgebildetes Plus für Böse.


## Regelprüfung (Ergänzung: neue Varianten)

Geprüft: `tb-10-minion-jagd`, `tb-10-kopfgeld`, `tb-10-doppelt-benebelt`.
Befehl: `cd tools && python -m botc validate ../setups/trouble-brewing/10-spieler.yaml -v` → 0 Fehler, 0 Warnungen. Hinweise: kopfgeld (tb-spy-no-misdirect, tb-spy-ravenkeeper), doppelt-benebelt (tb-drunk-poisoner) – Hints, kein Quittierzwang.
Basisverteilung 10 Spieler: 7 TF / 0 OS / 2 M / 1 D. Traveller: 0.

### tb-10-minion-jagd – BESTANDEN (mit Anmerkung)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7/0/2/1 – korrekt | – |
| Bluffs | librarian, undertaker, monk – ok; Librarian bei 0 OS zeigt 0 | regeldetails.md |
| Nacht 1 | Poisoner → Investigator → Chef → Empath → FT – korrekt | – |
| Vergiftete Virgin verbraucht ihre Fähigkeit | **korrekt, verifiziert**: „even if the Virgin was poisoned or drunk“ | [Virgin](https://wiki.bloodontheclocktower.com/Virgin) |
| Mayor-Umleitung auf Ravenkeeper weckt diesen | korrekt (Nachttod) | [Mayor](https://wiki.bloodontheclocktower.com/Mayor) |
| Imp-Selbstmord mit SW + Poisoner | korrekt | regeldetails.md |
| „Anders als Volle Information“ | stimmt (dort WW/Lib/UT/Monk) | 10-spieler.yaml |

Anmerkung: „Virgin und Ravenkeeper liefern öffentlich überprüfbare Bestätigungen“ – nur die Virgin-Auslösung ist öffentlich; die Ravenkeeper-Info ist privat und nicht überprüfbar. Formulierung präzisieren (optional).

### tb-10-kopfgeld – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7/0/2/1 – korrekt | – |
| Bluffs | chef, fortuneteller, monk – nicht im Spiel | – |
| Nacht 1 | Washerwoman → Investigator → Empath → Spy – korrekt | – |
| Spy nie Dämon → Slayer-Schuss wirkungslos | korrekt | [Spy](https://wiki.bloodontheclocktower.com/Spy) |
| Spy registriert für Undertaker/Ravenkeeper als gute Rolle, auch tot | korrekt („even if dead“) | [Spy](https://wiki.bloodontheclocktower.com/Spy) |
| SW nach Slayer-Treffer ≥5 Lebende | korrekt | [Scarlet Woman](https://wiki.bloodontheclocktower.com/Scarlet_Woman) |
| Hinweis des Auftraggebers „vergiftete Virgin“ | nicht anwendbar – keine Virgin und kein Poisoner in dieser Variante | – |
| „Anders als Showdown in Ravenswood: kein Poisoner, Monk, Virgin“ | stimmt | 10-spieler.yaml |

### tb-10-doppelt-benebelt – ÜBERARBEITEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Baron +2 OS: 5 TF / 2 OS (butler, drunk) / 2 M / 1 D – korrekt | [Baron](https://wiki.bloodontheclocktower.com/Baron) |
| drunk_as | slayer – nicht im Spiel, nicht als Bluff | validate |
| Bluffs | chef, monk, saint – Saint-Bluff (Outsider) begründet, „schützt aber nicht“ korrekt | regeldetails.md |
| Nacht 1 | Poisoner → Empath → FT → Butler – korrekt; Drunk-Slayer wacht nie | – |
| Vergiftete Virgin verbraucht Fähigkeit | korrekt | [Virgin](https://wiki.bloodontheclocktower.com/Virgin) |
| Vergifteter Mayor lenkt nicht um | korrekt | – |
| Tipp „niemand kann sie [die Outsider] bestätigen (kein Librarian)“ | **falsch**: Der Undertaker sieht bei Hinrichtung des Drunk „Drunk“ bzw. den Butler | [Undertaker](https://wiki.bloodontheclocktower.com/Undertaker) |
| Fehlender Hinweis: Drunk (hält sich für Slayer) oder Butler nominiert die Virgin | nicht erwähnt – Outsider werden nicht hingerichtet, Virgin-Fähigkeit verbraucht | [Virgin](https://wiki.bloodontheclocktower.com/Virgin), Beispiel „The Drunk … nominates the Virgin. The Drunk remains alive“ |

Korrektur:
1. Tipp umformulieren, z. B. „… kein Librarian; nur der Undertaker kann einen hingerichteten Outsider bestätigen“.
2. watch_out ergänzen: „Nominiert der Drunk (glaubt Slayer) oder der Butler die Virgin, wird niemand hingerichtet – beide sind Outsider; die Virgin-Fähigkeit ist trotzdem verbraucht.“


# Ergänzung 2026-12-15: Runde 2

## Balance-Kritik (Ergänzung, Runde 2)

Befehl: `cd tools && python -m botc score ../setups/trouble-brewing/10-spieler.yaml` → tb-10-minion-jagd z = +0,70, P13. Jaccard: ad-hoc-Skript (Nicht-Dämon-Rollen, Nachbarzahlen 9–11).

### tb-10-minion-jagd (einsteiger) – z = +0,70, P13
- **Korrektur umgesetzt:** Soldier statt Mayor, Bluff-Alternativen, Begründung, watch_out und tips sind sauber angepasst. Es gibt keine Mayor-Reste außer dem gewollten Bluff. Das Mayor-Übergewicht bei 10 ist weg, die Storyteller-Last ist einsteigergerecht.
- **Neues Problem, durch meinen eigenen Vorschlag aus Runde 1 entstanden:** Jaccard zu **tb-11-einsteiger** (einsteiger, Nachbarzahl, Status geprueft) steigt von 0,58 auf **0,73**. Gemeinsam sind Investigator, Empath, Fortune Teller, Ravenkeeper, Virgin, Soldier, Poisoner und Scarlet Woman. Der Unterschied ist nur Chef gegen Washerwoman plus Drunk-Monk. Das ist der höchste Wert im Block und liegt über den 0,71, die bei tb-13-totenwache als „Klon“ gewertet wurden. Wer 10 und 11 hintereinander als Lernrunde spielt, bekommt fast denselben Beutel.
- **Gut/Böse optimal:** Unverändert gegenüber Runde 1, gut-lastig, für eine Lernrunde passend. Der Soldier tut wenig (ohne Spy kennt Böse ihn nicht, also wirkt er als Schutz), das ist in Ordnung.
- **Korrektur (Pflicht), Probetausche bewertet:**
  - **Virgin → Monk:** z = +0,70, P13, Jaccard maximal 0,58 (tb-11-einsteiger). Das ist der minimale Eingriff. Folgen: Monk aus bluffs.recommended entfernen (z. B. `librarian, undertaker, mayor`, Alternative washerwoman), Virgin-Hinweise in watch_out/tips streichen, in der Begründung „Bestätigungs- und Schutzrollen“ durch „Schutzrollen (Monk, Soldier)“ ersetzen. Monk ab Nacht 2 erklären, Hinweis, dass ein vergifteter Monk nicht schützt.
  - Alternative mit mehr Abstand: **Empath → Undertaker und Soldier → Monk:** z = +0,41, P13, Jaccard maximal 0,50. Allerdings verliert die Minion-Jagd den Empath, und der Undertaker ist ohnehin die häufigste Rolle (25 von 36). Deshalb ist das nur die zweite Wahl.
  - Nicht empfohlen: Soldier → Washerwoman oder Ravenkeeper → Washerwoman (jeweils 0,73), Ravenkeeper → Undertaker (0,58, aber dann 0,58 auch zu tb-11-falsche-faehrten und Undertaker-Übergewicht).
- **Urteil: ÜBERARBEITEN** (Virgin → Monk)

### Feedback zur Heuristik
- Alle sechs Probetausche (Soldier, Ravenkeeper oder Virgin gegen Monk, Undertaker oder Washerwoman) ergeben exakt z = +0,70 und P13. In diesem Bereich unterscheidet die Heuristik die Townsfolk praktisch nicht. Für die Auswahl entscheidet dann allein die Abwechslung. Das spricht erneut für eine Jaccard-Kennzahl in `coverage` oder `validate` (Warnung ab etwa 0,65 zu Nachbarzahlen gleicher Stufe), sonst erzeugt eine Korrektur unbemerkt den nächsten Klon, wie hier.


## Regelprüfung (Ergänzung, Runde 2)

Befehl: `cd tools && python -m botc validate ../setups/trouble-brewing/10-spieler.yaml -v` → 0 Fehler, 0 Warnungen (Hinweis tb-drunk-poisoner bei doppelt-benebelt).

### tb-10-minion-jagd (Mayor → Soldier)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 10 Spieler: 7 TF / 0 OS / 2 M (poisoner, scarletwoman) / 1 D, 0 Traveller – korrekt | data/rules/player-counts.yaml |
| Bluffs | librarian, undertaker, monk; Alt. washerwoman, mayor – nicht im Spiel | – |
| Nacht 1 | Poisoner → Investigator → Chef → Empath → FT – korrekt; Soldier/Ravenkeeper/Virgin wachen nicht | regeldetails.md |
| Soldier: nur vor Dämon sicher, vergiftet ungeschützt, Hinrichtung tötet; gesunder Soldier angegriffen → niemand stirbt (kein Mayor im Spiel) | korrekt | [Soldier](https://wiki.bloodontheclocktower.com/Soldier) |
| Runde-1-Anmerkung Ravenkeeper „öffentlich überprüfbar“ | behoben („private Info, die die Gruppe nur über seinen Claim erfährt“) | [Ravenkeeper](https://wiki.bloodontheclocktower.com/Ravenkeeper) |
| Mayor-Reste in watch_out/tips | entfernt | – |
| Virgin, Scarlet Woman, Imp-Selbstmord | unverändert korrekt | [Virgin](https://wiki.bloodontheclocktower.com/Virgin), [Scarlet Woman](https://wiki.bloodontheclocktower.com/Scarlet_Woman) |
| Tipp „Niemand ist gestorben“ ohne Grund | regelkonform (ST nennt keine Ursachen) | [Mayor](https://wiki.bloodontheclocktower.com/Mayor) (Analogie: „without saying how“) |

**Urteil: BESTANDEN.**

### tb-10-doppelt-benebelt (Textkorrekturen)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Baron +2 OS: 5 TF / 2 OS (butler, drunk) / 2 M / 1 D – korrekt | [Baron](https://wiki.bloodontheclocktower.com/Baron) |
| Runde-1-Befund Tipp „niemand kann Outsider bestätigen“ | behoben: „nur der Undertaker kann einen hingerichteten Outsider bestätigen“ – stimmt (kein Librarian/Washerwoman/Ravenkeeper) | [Undertaker](https://wiki.bloodontheclocktower.com/Undertaker) |
| Runde-1-Befund Drunk/Butler nominiert Virgin | behoben: niemand hingerichtet, Fähigkeit verbraucht | [Virgin](https://wiki.bloodontheclocktower.com/Virgin) |
| Quellen | Virgin, Undertaker ergänzt | – |

**Urteil: BESTANDEN.**
