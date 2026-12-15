# Prüfbericht Trouble Brewing – 9 Spieler

## Balance-Kritik (Runde 2)

Kennzahlen (`python3 -m botc score`, Branch `setups/trouble-brewing/06-10`): Einsteiger z=+1,27 / P30, Spion z=+1,27 / P71, Gift und Gin z=−0,39 / P71. `validate`: 0 Fehler, 1 Warnung `P-BALANCE` (tb-09-spion, quittiert), Hinweis `tb-drunk-poisoner` (tb-09-gift-und-gin).

### tb-09-einsteiger – Lernrunde mit Sicherheitsnetz – **OK**
- Die Punkte aus Runde 1 sind umgesetzt: Drunk hält sich jetzt für den Undertaker (falsche Info nach jeder Hinrichtung statt einer einzelnen Chef-Zahl), Bluffs `[librarian, ravenkeeper, soldier]`, Starpass-Hinweis korrigiert.
- **Gut optimal:** Washerwoman, Chef, Empath und FT liefern bis Tag 2 viel wahre Info. Der Monk verlängert das Leben des Empath. Gut ist klar Favorit, und das ist für eine Lernrunde gewollt (entspricht dem TPI-Startbeutel).
- **Böse optimal:** Imp blufft Ravenkeeper oder Soldier, die SW claimt Librarian und zeigt auf den echten Recluse. Böse kommt über das Sicherheitsnetz (SW übernimmt nach früher Imp-Hinrichtung) und über den Drunk-„Undertaker“ ins Spiel, der nach einer Fehlhinrichtung „Imp“ melden kann.
- **Restrisiko:** Ein Drunk-Undertaker, der nach einer Fehlhinrichtung „Imp“ meldet, kann eine Einsteigerrunde in ein falsches „Wir haben gewonnen“-Gefühl stürzen. Der Tipp „plausibel halten (eine andere Townsfolk-Rolle statt eines Minions)“ deckt das ab. Der Storyteller sollte ihn wirklich befolgen.
- **Abwechslung:** Chef + Empath + FT + Monk + SW gibt es auch in 07 und 10 (siehe `block-06-10.md`). Die Variante selbst muss deshalb nicht geändert werden. Ändern sollten sich eher 07 und 10.

### tb-09-spion – Der Spion im Grimoire – **ÜBERARBEITEN** (Quittierung von `P-BALANCE` nicht tragfähig)
- **Zur Quittierung:** Die Begründung trägt nur teilweise.
  - **Richtig:** Gut hat nur eine wiederkehrende Infoquelle (Empath), und der Spy weist den Imp in Nacht 2 auf sie hin.
  - **Überzogen:** Der Satz, der Spy könne „jede dieser Infos verbiegen“, stimmt so nicht. Spy und Recluse verbiegen eine Info nur, wenn sie selbst darin vorkommen (Investigator-Paar, Librarian-Paar, Chef-Paare, Empath-Nachbarn). Jede Verbiegung zeigt also auf Spy oder Recluse. Gut kann das kreuzen: Bestätigt der Librarian den Recluse, ist eine Investigator-Meldung auf ihn als Registrierung erklärbar, und der Partner im Paar wird verdächtig. Das Grimoire-Wissen des Spy verbessert die Bluffs, verfälscht aber keine Info.
  - **Zirkulär:** Die Begründung stützt sich auf das Urteil aus Runde 1, das einen Tauschvorschlag bei damals z=+1,14 betraf, nicht diese Fassung. Eine Prüfung ist keine Begründung dafür, dass die Variante fair ist. Mein Urteil aus Runde 1 („Butler-Fassung eher ausgeglichen“) nehme ich hiermit teilweise zurück: Ich halte die Variante jetzt für **leicht gut-lastig**, nicht für ausgeglichen.
- **Gut optimal:** Librarian, Investigator, Chef und Empath geben vier Nacht-1-Infos, die bis auf Spy/Recluse-Registrierung wahr sind. Ein Townsfolk nominiert früh die Virgin und bestätigt zwei Spieler. Gut hat bei 9 Spielern vier Hinrichtungen. Böse hat kein Sicherheitsnetz (keine SW), Starpass nur auf den Spy.
- **Böse optimal:** Der Spy nennt dem Imp den Empath (Kill in Nacht 2) und meidet die Virgin. Der Imp claimt Washerwoman mit einer aus dem Grimoire gebauten, stimmigen Info. Danach muss Böse vier Hinrichtungen lang mit Wort und Stimme überleben, ohne Gift und ohne Drunk. Der Butler gibt Böse dabei nichts.
- **Rolle, die kaum etwas tut:** Der **Butler**. Er nimmt Gut keine Info und Böse gewinnt nichts. Er wurde nur als harmloser Ersatz für den Saint gewählt.
- **Tauschvorschlag (geprüft an einer Kopie in /tmp):** **Butler → Drunk mit `drunk_as: fortuneteller`**: z=+0,71, P71, **im Profil, keine Warnung mehr**. Bluffs bleiben gültig (FT ist kein Bluff). Wirkung: Gut glaubt, eine zweite laufende Infoquelle zu haben, die aber falsch ist. Der Spy kennt den Drunk und kann dessen Fehlinfo stützen. Der Librarian kann den Drunk finden, das gibt Gut Gegenspiel. Das entspricht dem Hinweis aus `knowledge/trouble-brewing.md`, dass der Spy am besten mit Recluse und Drunk funktioniert. Dann entfällt die Quittierung ganz.
  - Weniger gut: `drunk_as: undertaker` oder `washerwoman` (z=+0,90, Warnung bleibt). Virgin → Soldier oder Chef → Soldier ändern z nicht (+1,27), siehe Feedback.
- Randnotiz zur Regelprüfung: „Praxistest 1“ existiert in `knowledge/praxistests.md`. Die aktuelle Begründung nennt ihn aber nicht mehr, Punkt (a) dort ist also erledigt.

### tb-09-gift-und-gin – Gift und Gin – **OK MIT ANMERKUNGEN**
- Runde-1-Vorschlag umgesetzt (Soldier → Undertaker), dazu eine Storyteller-Leitlinie für den Drunk-Empath. Damit hat Gut jetzt zwei echte laufende Quellen (FT, Undertaker), und der Drunk-Empath wird über den Undertaker aufdeckbar. Mein Urteil verschiebt sich von „eher böse“ auf **ausgeglichen** (z=−0,39 plausibel).
- **Gut optimal:** Chef + FT kreuzen, Undertaker prüft Hinrichtungen, Slayer schießt auf ein bestätigtes FT-„Ja“. Rückfallplan: Mayor-Finale.
- **Böse optimal:** Poisoner hält ab Nacht 2 den mutmaßlichen Slayer oder FT vergiftet, Imp tötet den FT. Siegpfad über den Saint: eine vergiftete Info oder der Drunk-Empath lenkt Gut auf ihn.
- **Abwechslung:** Saint + Slayer + Poisoner + Chef überschneidet sich stark mit `tb-08-heilig-und-vergiftet`. Ich schlage vor, das in 08 aufzulösen (dort Slayer → Virgin), nicht hier.
- Mayor steht hier wie in allen fünf Experten-Varianten des Blocks (siehe `block-06-10.md`). Mayor → Soldier würde z nicht ändern, aber P30 ergeben und damit für „experte“ unzulässig werden. Das ist ein Artefakt der Komplexitätsgewichte.

### Feedback zur Heuristik
1. **Registrierung ist keine allgemeine Fehlinformation.** Spy und Recluse verfälschen nur Infos über sich selbst. Die Heuristik kann das nicht abbilden, aber Begründungen sollten es nicht als „verbiegt jede Info“ formulieren.
2. **Grobe Stufen:** Bei 9 Spielern ändern viele inhaltlich verschiedene Tausche z gar nicht (Virgin/Chef → Soldier: jeweils +1,27). Ob die z-Grenze getroffen wird, hängt damit fast nur an der Wahl Outsider/Minion. Das ist ein Hinweis, dass Info-Rollen untereinander zu gleich gewichtet sind.
3. **Butler `risk 1`** ist bei 9+ Spielern eher zu hoch: Er schadet Gut kaum, nützt aber auch niemandem. Fairer wäre risk 0,5 und dafür ein „tote Rolle“-Hinweis.

## Regelprüfung (Runde 2)

Geprüft am 2026-12-15 durch `regel-pruefer` (überarbeitete Fassung). Quellen: offizielles Wiki, Seiten Imp, Scarlet_Woman, Recluse, Spy, Virgin, Butler, Investigator, Librarian, Undertaker, Drunk, Mayor, Slayer, Saint, Monk, Soldier, Poisoner, Fortune_Teller. Nacht-1-Reihenfolge gegen `python3 -m botc nightorder` und `knowledge/regeldetails.md` abgeglichen.

`python3 -m botc validate ../setups/trouble-brewing/09-spieler.yaml -v`: 0 Fehler. Eine Warnung `P-BALANCE` (z=+1,27, Profil „fortgeschritten“ −0,75…+0,75) bei tb-09-spion, die in `acknowledged_lints` quittiert ist. Der Zähler „1 quittierungspflichtige Warnungen“ zählt ausgelöste Warnungen, auch quittierte; es gibt kein `E-UNACKNOWLEDGED`. Dazu kommt ein Hinweis `tb-drunk-poisoner` bei tb-09-gift-und-gin, der nicht quittiert werden muss. Die Metriken sind aktuell (`score`: +1,27/P30, +1,27/P71, −0,39/P71).

Basisverteilung für 9 Spieler laut `data/rules/player-counts.yaml`: 5 Townsfolk / 2 Outsider / 1 Minion / 1 Demon. Keine Variante hat einen Setup-Modifikator (kein Baron), und alle haben 0 Traveller.

### tb-09-einsteiger – Lernrunde mit Sicherheitsnetz

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5/2/1/1 (washerwoman, chef, empath, fortuneteller, monk / recluse, drunk / scarletwoman / imp), 0 Traveller: korrekt | player-counts.yaml |
| `drunk_as: undertaker` | Der Undertaker ist nicht im Spiel und kein Bluff: korrekt | Wiki Drunk |
| Bluffs | librarian, ravenkeeper, soldier (+ investigator) sind nicht im Spiel, gut und nicht Drunk-Scheinrolle: korrekt | – |
| Bluff-Notizen (Librarian zeigt den Recluse, Ravenkeeper wirkt nur bei Nachttod, Soldier stirbt nachts nicht, ist aber hinrichtbar, Investigator muss die SW nennen) | korrekt. Eine echte Investigator-Info muss einen Minion zeigen, der im Spiel ist. | Wiki Soldier, Investigator |
| rationale: Empath/FT jede Nacht, Monk ab Nacht 2, kein Slayer/Saint, kein Gift, Drunk-Undertaker nach jeder Hinrichtung mit evtl. falscher Info | korrekt | Wiki Monk, Undertaker, Drunk („may give them false information“) |
| first_night: Minion-/Dämon-Info, Washerwoman, Chef, Empath, FT (Red Herring guter Spieler) | korrekt, entspricht `nightorder`. Monk, Imp und Drunk-Undertaker wachen in Nacht 1 nicht auf. | nightorder; Wiki Fortune Teller |
| watch_out Drunk-Undertaker nur nach Hinrichtung | korrekt | Wiki Undertaker |
| watch_out Scarlet Woman „unmittelbar vor dem Tod … mindestens fünf … (Traveller zählen nicht)“ | korrekt (Korrektur aus Runde 1 umgesetzt) | Wiki Scarlet Woman |
| watch_out Recluse „… für Empath, Fortune Teller, Chef und **Ravenkeeper**“ | Ungenau: Der Ravenkeeper ist nur ein Bluff und nicht im Spiel, die Nennung ist gegenstandslos. Empath, FT und Chef stimmen. | Setup `characters`; Wiki Recluse |
| watch_out Monk ab Nacht 2, nicht selbst | korrekt | Wiki Monk |
| watch_out „Tötet sich der Imp selbst **und leben mindestens fünf Spieler**, wird die Scarlet Woman zum Imp“ | **FEHLER**: Für den Starpass gibt es keine Bedingung an die Spielerzahl. Laut Imp-Fähigkeit wird ein lebender Minion zum Imp. Die SW ist hier der einzige Minion, also wird sie auch bei 4 oder weniger Lebenden zum Imp. Die Notiz verleitet dazu, das Spiel nach einem Starpass bei 4 Lebenden fälschlich für Gut zu beenden. | Wiki Imp: „If you kill yourself this way, a Minion becomes the Imp.“ / „choose an alive Minion“. Die 5-Spieler-Grenze steht nur bei der Scarlet Woman. |
| tips | keine fehlerhaften Regelbehauptungen | – |
| acknowledged_lints `[]` | korrekt, es wird nichts ausgelöst | validate |

**Urteil: DURCHGEFALLEN.** Korrektur:
1. watch_out Starpass: „und leben mindestens fünf Spieler“ streichen, z. B. „Tötet sich der Imp selbst, wird die Scarlet Woman (einziger Minion) zum Imp, unabhängig von der Spielerzahl. Sie sofort wecken und informieren; sie tötet in dieser Nacht nicht mehr.“
2. (Anmerkung) watch_out Recluse: „Ravenkeeper“ streichen, weil er nicht im Spiel ist.

### tb-09-spion – Der Spion im Grimoire

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5/2/1/1 (librarian, investigator, chef, empath, virgin / recluse, butler / spy / imp), 0 Traveller: korrekt | player-counts.yaml |
| Bluffs | washerwoman, ravenkeeper, soldier (+ monk) sind nicht im Spiel: korrekt | – |
| bluffs.notes | korrekt | Wiki Spy, Soldier |
| rationale: Spy sieht jede Nacht das Grimoire und kann als gut/Townsfolk/Outsider registrieren | korrekt | Wiki Spy |
| rationale: Empath ist einzige wiederkehrende Infoquelle | korrekt (Butler und Virgin liefern keine Info) | – |
| rationale: Virgin bestätigt Townsfolk; Spy-Nominierung → Hinrichtung, wirkt gut | korrekt (Korrektur aus Runde 1 umgesetzt) | Wiki Virgin („Beware the Spy!“), Spy |
| first_night: Librarian (Spy als Outsider), Investigator (Recluse als Minion), Chef, Empath, Butler, Spy | korrekt, Reihenfolge entspricht `nightorder` | Wiki Librarian, Investigator, Recluse, Spy, Butler („each night, including the first“) |
| watch_out Virgin/Spy, Butler-Stimmregel, Registrierung ohne Fähigkeit | korrekt | Wiki Virgin, Butler, Spy, Recluse |
| tips | keine Regelbehauptungen | – |
| acknowledged_lints `P-BALANCE` | Die Begründung ist inhaltlich vertretbar, aber unsauber belegt. (a) Eine „Praxistest 1“ gibt es im Bericht nicht, die Balance-Kritik (Runde 1) hat keine Simulation gemacht. (b) Die Balance-Kritik hat Spy + Butler + Recluse mit einer laufenden Inforolle als „eher ausgeglichen“ eingeschätzt, bei damals z=+1,14. Bewertet wurde ein Tauschvorschlag, nicht diese Fassung (z=+1,27). (c) „fünf Startinfos“: Virgin und Empath sind keine reinen Startinfos. | dieser Bericht, Abschnitt Balance-Kritik |

**Urteil: BESTANDEN MIT ANMERKUNGEN.** Begründung von `P-BALANCE` präzisieren: „Praxistest 1“ durch „Balance-Kritik Runde 1, Feedback Punkt 4“ ersetzen und „Startinfos“ durch „Inforollen“. Die Balance-Kritik Runde 2 sollte die Fairness-Aussage für genau diese Fassung bestätigen.

### tb-09-gift-und-gin – Gift und Gin

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5/2/1/1 (chef, fortuneteller, undertaker, slayer, mayor / saint, drunk / poisoner / imp), 0 Traveller: korrekt | player-counts.yaml |
| `drunk_as: empath` | Der Empath ist nicht im Spiel und kein Bluff: korrekt | Wiki Drunk |
| Bluffs | ravenkeeper, monk, washerwoman (+ soldier) sind nicht im Spiel: korrekt | – |
| bluffs.notes Virgin: Nominierung durch echten Townsfolk → nichts passiert | korrekt (bei einem echten Townsfolk-Nominierer würde eine echte Virgin hinrichten) | Wiki Virgin |
| rationale: ohne Scarlet Woman entscheidet ein Slayer-Treffer auf den Imp das Spiel | korrekt | Wiki Slayer („The Imp dies, and good wins!“), Scarlet Woman |
| first_night: Poisoner → Chef → Drunk-Empath → FT | korrekt (Korrektur aus Runde 1 umgesetzt), entspricht `nightorder` | Wiki Poisoner („each night“) |
| watch_out vergifteter Slayer verbraucht Fähigkeit | korrekt | Wiki Slayer, Poisoner |
| watch_out Saint-Hinrichtung → Böse gewinnt, außer vergiftet | korrekt | Wiki Saint, Poisoner („a poisoned Saint is executed and dies, and the game continues“) |
| watch_out Mayor: stattdessen stirbt ein anderer, Mayor überlebt; 3 Lebende ohne Hinrichtung → Gut gewinnt | korrekt (Korrektur aus Runde 1 umgesetzt) | Wiki Mayor |
| watch_out Undertaker nur nach Hinrichtung | korrekt | Wiki Undertaker |
| tips | keine fehlerhaften Regelbehauptungen | – |
| acknowledged_lints `[]` | korrekt. `tb-drunk-poisoner` ist nur ein Hinweis, die rationale nennt die zwei unzuverlässigen Quellen offen. | lints.yaml, validate |

**Urteil: BESTANDEN.**

### Vorschlag für regeldetails.md
- **Imp-Starpass hat keine Spielerzahl-Bedingung:** Tötet sich der Imp selbst, wird immer ein lebender Minion zum Imp, auch bei weniger als 5 Lebenden. Die 5-Spieler-Grenze gilt nur für die Fähigkeit der Scarlet Woman (Dämon stirbt auf anderem Weg, z. B. durch Hinrichtung oder Slayer). Der bestehende Punkt „(bei Scarlet Woman und ≥5 Lebenden sie)“ betrifft nur die Frage, welcher Minion es wird, wenn es mehrere gibt. Er wird leicht als allgemeine Bedingung missverstanden und sollte so präzisiert werden. [Imp](https://wiki.bloodontheclocktower.com/Imp)
- **Storyteller-Hinweise nur zu Rollen im Spiel:** Registrierungshinweise (Recluse/Spy) sollten nur Rollen nennen, die tatsächlich im Spiel sind, nicht Bluff-Rollen.

## Regelprüfung (Runde 3)

Geprüft am 2026-12-15 durch `regel-pruefer`, Stand Commit 2f7b9a5. Quellen: offizielles Wiki, Seiten Imp, Scarlet_Woman, Recluse, Spy, Virgin, Butler, Investigator, Librarian, Undertaker, Drunk, Mayor, Slayer, Saint, Monk, Soldier, Poisoner, Fortune_Teller, Empath, Chef.

`validate -v`: 0 Fehler. 1 Warnung `P-BALANCE` (tb-09-spion, z=+1,27), quittiert. 1 Hinweis `tb-drunk-poisoner` (tb-09-gift-und-gin). Verteilung unverändert 5/2/1/1 je Variante, kein Modifikator, 0 Traveller.

### tb-09-einsteiger

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Korrektur Runde 2: Starpass ohne Spielerzahl-Bedingung | umgesetzt („unabhängig von der Zahl der Lebenden“) | Wiki Imp |
| Korrektur Runde 2: Recluse-Hinweis ohne Ravenkeeper | umgesetzt (Empath, FT, Chef, alle im Spiel) | Wiki Recluse |
| Bluffs librarian, ravenkeeper, soldier (+ investigator) | nicht im Spiel, nicht `drunk_as` (undertaker): korrekt | Wiki Drunk |
| rationale Drunk-Undertaker nach jeder Hinrichtung, Info darf falsch sein | korrekt | Wiki Undertaker, Drunk |
| first_night | unverändert korrekt | nightorder |
| acknowledged_lints `[]` | korrekt | validate |

**Urteil: BESTANDEN.**

### tb-09-spion

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Inhalt (Rollen, Bluffs, Nacht 1, watch_out) | unverändert gegenüber Runde 2, weiterhin korrekt | Wiki Spy, Virgin, Butler, Recluse |
| acknowledged_lints `P-BALANCE` | Die Anmerkungen aus Runde 2 sind umgesetzt: kein „Praxistest 1“ und keine „Startinfos“ mehr. Die Berufung auf die Balance-Kritik Runde 1 (Feedback 4: Spy + Butler + Recluse „eher ausgeglichen“) ist zutreffend. Dass die Bestätigung noch aussteht, wird offen gesagt. Die Begründung ist ehrlich. | Abschnitt Balance-Kritik |

**Urteil: BESTANDEN.** (Die inhaltliche Bestätigung der Fairness ist Sache der Balance-Kritik.)

### tb-09-gift-und-gin

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Inhalt | unverändert gegenüber Runde 2, weiterhin korrekt | Wiki Slayer, Saint, Poisoner, Mayor, Undertaker, Virgin |
| acknowledged_lints `[]` | korrekt (`tb-drunk-poisoner` ist ein Hinweis, in der rationale offen benannt) | validate |

**Urteil: BESTANDEN.**

## Regelprüfung (Runde 4)

Geprüft am 2026-12-15 durch `regel-pruefer`, Stand Commit d3ea0be. Quellen: offizielles Wiki, Seiten Drunk, Fortune_Teller, Spy, Recluse, Empath, Librarian, Investigator.

`validate -v`: 0 Fehler, 0 Warnungen. Die `P-BALANCE`-Warnung bei tb-09-spion tritt nicht mehr auf (z=+0,75), deshalb ist `acknowledged_lints: []` richtig. Ein Hinweis `tb-drunk-poisoner` (tb-09-gift-und-gin) muss nicht quittiert werden. Verteilung je Variante 5/2/1/1, kein Modifikator, 0 Traveller. Nacht 1 entspricht `nightorder`.

### tb-09-einsteiger

`first_night` wurde nur auf die Standardtexte umgestellt und entspricht `nightorder`. Sonst ist der Stand derselbe wie in Runde 3. **Urteil: BESTANDEN.**

### tb-09-spion – Der Spion im Grimoire (Butler → Drunk als Fortune Teller)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5/2/1/1 (librarian, investigator, chef, empath, virgin / recluse, drunk / spy / imp): korrekt | player-counts.yaml |
| `drunk_as: fortuneteller` | nicht im Spiel, kein Bluff (washerwoman, ravenkeeper, soldier, monk): korrekt | Wiki Drunk |
| first_night: … Empath → Drunk (als FT) → Spy | korrekt, entspricht `nightorder` | Wiki Drunk („If that character wakes at night, the Drunk wakes.“) |
| watch_out (neu): Drunk wie FT wecken, Antworten dürfen falsch sein; rationale „womöglich falsche Ja/Nein-Antworten“ | korrekt, die Drunk-Fähigkeit wirkt nicht | Wiki Drunk („You may give them false information.“) |
| acknowledged_lints `[]` | korrekt, P-BALANCE wird nicht mehr ausgelöst | validate |
| rationale „Der Empath ist die einzige **verlässliche** wiederkehrende Infoquelle“ | Anmerkung: Auch der Empath ist hier nicht verlässlich. Der Spy kann für ihn als gut registrieren, der Recluse als böse. Der Satz davor nennt nur Librarian, Investigator und Chef und erweckt so den Eindruck, der Empath sei sicher. | Wiki Spy (Beispiel Empath: „the Empath learns 0 because the Spy registers as good“), Wiki Recluse (Beispiel Empath) |
| sources | Anmerkung: Der Butler-Link ist veraltet, Drunk fehlt | – |

**Urteil: BESTANDEN MIT ANMERKUNGEN.** „die einzige verlässliche wiederkehrende Infoquelle“ → „die einzige echte wiederkehrende Infoquelle (auch sie kann der Spy oder Recluse durch Registrierung verbiegen)“. In `sources` Butler durch Drunk ersetzen.

### tb-09-gift-und-gin

`first_night` wurde auf die Standardtexte umgestellt: Poisoner → Chef → Drunk (als Empath) → FT entspricht `nightorder`. Sonst ist der Stand derselbe wie in Runde 3. **Urteil: BESTANDEN.**

## Regelprüfung (Runde 5)

Geprüft: nur die Änderungen aus Commit 3d1969b. `python3 -m botc validate ../setups/trouble-brewing -v`: 0 Fehler, 0 Warnungen. Ein HINT für `tb-09-gift-und-gin` betrifft eine andere Variante.

### tb-09-spion – Empath-Satz und Quellen

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| rationale „Der Empath ist die einzige echte wiederkehrende Infoquelle (auch ihn können Spy und Recluse durch Registrierung verbiegen)“ | korrekt. Die übrigen Rollen sind einmalige Infos (Librarian, Investigator, Chef) oder die Virgin, und der „Fortune Teller“ ist der Drunk. Der Spy kann für den Empath als gut registrieren, der Recluse als böse. | Wiki Empath (Tips & Tricks), Wiki Recluse |
| sources: Butler → Drunk | korrekt, der Butler ist nicht mehr im Beutel, der Drunk schon | Wiki Drunk |

**Urteil: BESTANDEN.**
