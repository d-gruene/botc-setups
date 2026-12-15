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


---

# Ergänzung 2026-12-15: drei weitere Varianten (Runde 1)

## Balance-Kritik (Ergänzung: neue Varianten)

Kennzahlen: `cd tools && python -m botc score ../setups/trouble-brewing/09-spieler.yaml`

### tb-09-stimmen-der-toten (einsteiger) – z = +1,31, P4
- Die Idee „Info aus Toden“ (Undertaker, Ravenkeeper) ist gegenüber tb-09-einsteiger erkennbar anders (Jaccard 0,23). Ein Drunk, der sich für den Monk hält, ist eine sanfte Einführung in den Drunk: Der Fehler zeigt sich erst, wenn ein geschützter Spieler stirbt.
- **Gut optimal:** Investigator, Librarian und Empath geben bis Tag 1 einen harten Kern. Bei zwei Bösen unter neun Spielern ist die Scarlet Woman nach der Investigator-Info auf zwei Spieler eingegrenzt.
- **Böse optimal:** Der Imp tötet in Nacht 2 den Empath und blufft Soldier, damit er für Nachtangriffe nicht in Frage kommt. Den Ravenkeeper muss er meiden, kennt ihn aber nicht. Die Scarlet Woman rettet einmal. Gut ist klar vorn, für eine Lernrunde ist das gewollt. z liegt am oberen Profilrand.
- **Wenig Weckmomente für eine Einsteigerrunde:** Investigator und Librarian wachen nur in Nacht 1 auf, Undertaker und Ravenkeeper nur bedingt. Regelmäßig wachen nur Empath, Butler und der Drunk-Monk. Das widerspricht ein Stück der Bakery/TPI-Empfehlung „viele nächtlich aktive Rollen“, löst aber keine Lint aus.
- Butler und Drunk-als-Monk tauchen im Block wiederholt auf (Drunk-als-Monk auch in tb-11-einsteiger).
- **Urteil: OK**

### tb-09-bollwerk (fortgeschritten) – z = +0,56, P59
- **Eigenständigkeit:** Gegenüber tb-09-spion (gleiche Stufe) ist der Beutel fast vollständig anders (Jaccard 0,07). Der gemeldete „knappe Abstand“ betrifft nur die Kennzahlen (beide P59), nicht Rollen oder Spielgefühl. Echte Nähe besteht zu tb-09-gift-und-gin (Poisoner, Saint, Mayor, Undertaker, Empath als Drunk-Rolle). Die Idee (Schutzwall statt Slayer/Drunk) trennt die beiden aber ausreichend.
- **Böse optimal:** Poisoner in Nacht 1 auf den Empath, den einzigen guten Infogeber in Nacht 1. Dann hat Gut am ersten Tag nichts Verlässliches. Danach pendelt der Poisoner zwischen Monk/Soldier (Kill ermöglichen) und Undertaker. Der Imp blufft Ravenkeeper.
- **Gut optimal:** Die vielen Nächte ohne Tod verlängern das Spiel und schaffen mehr Hinrichtungen, mehr Undertaker-Infos und ein realistisches Mayor-Finale. Das ist die eigentliche Siegroute von Gut. Gefahr: Bei so wenig Info sind die frühen Hinrichtungen Ratespiel, und der Saint ist unter sieben guten Spielern ein echtes Risiko. Insgesamt halte ich die Heuristik (leicht gut) für plausibel, aber das Ergebnis streut stark.
- **Regel nicht verifiziert:** watch_out behauptet, bei Mayor-Umleitung auf den Soldier oder auf ein vom Monk geschütztes Ziel sterbe niemand. Das bitte vom Regel-Prüfer anhand der Wiki-Seite des Mayor bestätigen lassen; ich habe es nicht geprüft.
- **Urteil: OK MIT ANMERKUNGEN**

### tb-09-doppelte-krone (experte) – z = +0,56, P59
- **Der Schwierigkeitsgrad passt nicht:** Laut Projektdefinition heißt experte „viel Fehlinformation, höhere Storyteller-Last“. Diese Variante hat die wenigste Fehlinformation aller sechs 9er-Beutel: kein Gift, kein Drunk, kein Spy, nur den Recluse. Die Komplexität (P59) entspricht exakt der fortgeschrittenen Variante tb-09-bollwerk.
- **Nähe zu einem Einsteiger-Beutel:** Sechs von acht Nicht-Dämon-Rollen teilt sie mit tb-10-minion-jagd (einsteiger): Investigator, Fortune Teller, Ravenkeeper, Virgin, Mayor, Scarlet Woman. Jaccard 0,55. Ein Experten-Beutel, der eine Spielerzahl weiter als Lernrunde läuft, ist nicht „experte“.
- **Gut optimal:** Der Investigator grenzt in Nacht 1 die Scarlet Woman (oder den Recluse) auf zwei Spieler ein. Der Fortune Teller testet jede Nacht zwei Spieler zuverlässig, nur Red Herring und Recluse stören. Mit Virgin und Mayor ist Gut klar vorn. Ich sehe Gut deutlicher vorn als die Heuristik.
- **Böse optimal:** Der Imp tötet in Nacht 2 den Fortune Teller (der Imp handelt vor ihm), blufft Chef und drängt auf die Hinrichtung des Saint. Da Böse nicht weiß, wer der Saint ist, bleibt das Glückssache. TPI: Ein Spiel ohne Gift oder Droge fühlt sich für Böse unfair an. Hier trifft das voll zu.
- **Korrektur:** Scarlet Woman gegen Spy tauschen. Probeweise bewertet: z = −0,18, P92. Das passt ins Experten-Profil, und das Thema „alle Fähigkeiten funktionieren, die Täuschung liegt in der Registrierung“ wird stärker: Der Recluse erscheint böse, der Spy gut. Dazu kommen Spy und Saint als Experten-Druck. Folgen: Lint tb-spy-saint quittieren (Experten-Herausforderung), tb-spy-ravenkeeper ist nur ein Hinweis. Titel und Begründung („doppelte Krone“ = Scarlet Woman) anpassen. Bluffs prüfen: Der Spy kennt alle Rollen, Chef/Monk/Soldier bleiben passend.
- **Urteil: ÜBERARBEITEN**


## Regelprüfung (Ergänzung: neue Varianten)

Geprüft: `tb-09-stimmen-der-toten`, `tb-09-bollwerk`, `tb-09-doppelte-krone`.
Befehl: `cd tools && python -m botc validate ../setups/trouble-brewing/09-spieler.yaml -v` → 0 Fehler, 0 Warnungen; keine Hinweise zu den neuen Varianten.
Basisverteilung 9 Spieler: 5 TF / 2 OS / 1 M / 1 D. Traveller: 0.

### tb-09-stimmen-der-toten – BESTANDEN (mit Anmerkung)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5 TF / 2 OS (butler, drunk) / 1 M / 1 D – korrekt | – |
| drunk_as | monk – nicht im Spiel, nicht als Bluff | validate |
| Bluffs | washerwoman, chef, soldier – ok; Monk ausdrücklich ausgeschlossen | – |
| Nacht 1 | Librarian → Investigator → Empath → Butler – korrekt; Drunk-Monk erst ab N2 | – |
| Librarian darf den Drunk als „Drunk“ zeigen | korrekt | [Librarian](https://wiki.bloodontheclocktower.com/Librarian) |
| Butler: ST überwacht nicht; tot freie Stimme (mit Vote-Token) | korrekt | [Butler](https://wiki.bloodontheclocktower.com/Butler): „It is not the Storyteller's responsibility to monitor the Butler“, „Because dead players have no ability, the Butler may vote with their vote token at any time“ |
| Ravenkeeper ohne Gift/Recluse/Spy immer korrekt | korrekt (kein Spy, kein Recluse, kein Poisoner) | – |
| Scarlet Woman / Imp-Selbstmord | korrekt | [Scarlet Woman](https://wiki.bloodontheclocktower.com/Scarlet_Woman) |

Anmerkung: Der Zusatz „(oder 0, wenn keine Outsider im Spiel sind)“ beim Librarian ist hier gegenstandslos (2 Outsider) – kann entfallen.

### tb-09-bollwerk – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5 TF / 2 OS (butler, saint) / 1 M / 1 D – korrekt | – |
| Bluffs | ravenkeeper, chef, washerwoman – nicht im Spiel | – |
| Nacht 1 | Poisoner → Empath → Butler – korrekt | – |
| Mayor-Ersatztod auf Soldier/Monk-geschützten Spieler → niemand stirbt | **korrekt, verifiziert**: „the Soldier, or a player protected by the Monk, that player does not die tonight.“ | [Mayor](https://wiki.bloodontheclocktower.com/Mayor) |
| ST darf Mayor sterben lassen, wenn Gut früh sicher ist | korrekt (Wiki-Empfehlung „On rare occasions …“) | [Mayor](https://wiki.bloodontheclocktower.com/Mayor) |
| Soldier/Monk/Saint vergiftet | korrekt | regeldetails.md |
| Zählung „zwei laufende Infoquellen (Empath, Undertaker)“ | stimmt | – |

Redaktionell (optional): „Wählt er dafür den Soldier …“ – „er“ ist der Storyteller, liest sich aber wie „der Mayor“.

### tb-09-doppelte-krone – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5 TF / 2 OS (saint, recluse) / 1 M / 1 D – korrekt | – |
| Bluffs | chef, monk, soldier; Alternative butler (Outsider) mit Begründung | regeldetails.md |
| Nacht 1 | Investigator → FT – korrekt | – |
| Recluse für Investigator/FT/Ravenkeeper | korrekt | [Recluse](https://wiki.bloodontheclocktower.com/Recluse) |
| Saint ohne Poisoner/Drunk nie vergiftet | korrekt (kein Drunk im Spiel) | – |
| Virgin + Recluse-Nominierung: nichts passiert | korrekt | [Virgin](https://wiki.bloodontheclocktower.com/Virgin) |
| Scarlet Woman ≥5 vor dem Tod, auch wenn danach 4 | korrekt | [Scarlet Woman](https://wiki.bloodontheclocktower.com/Scarlet_Woman) |


# Ergänzung 2026-12-15: Runde 2

## Balance-Kritik (Ergänzung, Runde 2)

Befehl: `cd tools && python -m botc score ../setups/trouble-brewing/09-spieler.yaml` → tb-09-doppelte-krone z = −0,18, P92. `validate ../setups/trouble-brewing/` → 0 Fehler, tb-spy-saint quittiert.

### tb-09-doppelte-krone „Vertauschte Masken“ (experte) – z = −0,18, P92
- **Korrektur umgesetzt:** Spy statt Scarlet Woman, Begründung, Titel, Nacht-1-Reihenfolge, Virgin/Ravenkeeper-Registrierung und Imp-Selbstmord sind konsistent. Es gibt keine Reste von „Krone“ oder „Erbin“ im Text. Nur die ID `doppelte-krone` passt nicht mehr zum Inhalt. Wenn IDs noch umbenannt werden dürfen (Status entwurf), sollte sie geändert werden, z. B. `tb-09-vertauschte-masken`.
- **Böse optimal:** Der Spy liest in Nacht 1 Fortune Teller, Saint und Mayor. Der Imp tötet in Nacht 2 den Fortune Teller, der also nur eine Nacht Info liefert. Der Spy behauptet Saint als Doppel-Claim (stärkster Zug): Gut kann dann keinen der beiden hinrichten, ohne die Niederlage zu riskieren, und es gibt weder Librarian noch Undertaker zur Auflösung. Beim Investigator lässt der Storyteller den Spy herausfallen und zeigt den Recluse.
- **Gut optimal:** Der Fortune Teller grenzt in Nacht 1 ein. Die Virgin prüft den Spy: Nominiert er sie und registriert als Townsfolk, stirbt er, und die Hinrichtung wirkt bestätigend. Das ist eine echte Falle für Gut. Ein Imp-Treffer beendet das Spiel sofort, weil es keine Scarlet Woman gibt. Ich sehe Böse leicht vorn, für experte passend. Die Heuristik (ausgeglichen) liegt nah dran.
- **Schwierigkeitsgrad passt jetzt:** P92 und eine hohe Registrierungslast. Ein Einsteiger-Klon ist es nicht mehr, Jaccard zu tb-10-minion-jagd sinkt von 0,55 auf 0,31.
- **Neue Ähnlichkeiten:** Höchster Wert 0,33 zu tb-09-spion (Investigator, Recluse, Spy, Virgin), unkritisch. Thematisch sind jetzt aber zwei der sechs 9er-Beutel Spy-plus-Recluse-Registrierungsspiele. Die Abgrenzung (Drunk gegen Saint-Falle) steht in der Begründung und genügt. Im Block 8–13 ist es nach tb-12-klingen-im-dunkeln der zweite Beutel mit Spy und Saint, das ist noch kein Muster.
- **Urteil: OK MIT ANMERKUNGEN** (ID anpassen, falls zulässig)


## Regelprüfung (Ergänzung, Runde 2)

Befehl: `cd tools && python -m botc validate ../setups/trouble-brewing/09-spieler.yaml -v` → 0 Fehler, 1 Warnung (tb-spy-saint, quittiert); Hinweis tb-spy-ravenkeeper.

### tb-09-doppelte-krone – Vertauschte Masken (Scarlet Woman → Spy)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 9 Spieler: 5 TF (investigator, FT, ravenkeeper, virgin, mayor) / 2 OS (saint, recluse) / 1 M (spy) / 1 D, kein Modifikator, 0 Traveller – korrekt | data/rules/player-counts.yaml |
| Bluffs | chef, monk, soldier; Alt. empath, butler – nicht im Spiel; Butler-Outsider-Bluff begründet | regeldetails.md |
| Nacht 1 | Minion-Info → Dämon-Info → Investigator → FT → Spy – korrekt; Ravenkeeper/Virgin/Mayor wachen nicht | regeldetails.md |
| Spy registriert für Investigator, Ravenkeeper, Virgin als gut/Townsfolk/Outsider | korrekt | [Spy](https://wiki.bloodontheclocktower.com/Spy) („might register as good & as a Townsfolk or Outsider, even if dead“) |
| Spy beeinflusst FT nie; falsches Ja nur Recluse/Red Herring | korrekt | [Spy](https://wiki.bloodontheclocktower.com/Spy), regeldetails.md |
| Investigator: Recluse darf als beliebiger Minion (auch „Spy“) gezeigt werden | korrekt (Wiki-Beispiel: Recluse registriert als Poisoner) | [Investigator](https://wiki.bloodontheclocktower.com/Investigator) |
| Spy-Grimoire „so lange er möchte, mit Zeitlimit“ | korrekt („for as long as they need“) | [Spy](https://wiki.bloodontheclocktower.com/Spy) |
| Virgin: Spy als Townsfolk → hingerichtet; Recluse → nichts | korrekt (Wiki-Beispiel Spy/Virgin) | [Virgin](https://wiki.bloodontheclocktower.com/Virgin), [Spy](https://wiki.bloodontheclocktower.com/Spy) |
| Saint nie vergiftet (kein Poisoner) | korrekt | [Saint](https://wiki.bloodontheclocktower.com/Saint) |
| „Ohne SW beendet eine Imp-Hinrichtung das Spiel; nur Selbstmord macht den Spy zum Imp“ | korrekt | [Imp](https://wiki.bloodontheclocktower.com/Imp) |
| watch_out Imp-Selbstmord: „wird der Spy als einziger Minion zum Imp – unabhängig von der Zahl der Lebenden“ | **unvollständig**: nur ein **lebender** Minion wird Imp („choose an alive Minion“). Ist der Spy tot, gibt es keinen Nachfolger | [Imp](https://wiki.bloodontheclocktower.com/Imp) |
| „Ihn sofort wecken; ab dann kein Grimoire“ | korrekt („Wake the new Imp, show them the YOU ARE info token, then the Imp token“) | [Imp](https://wiki.bloodontheclocktower.com/Imp) |
| Mayor-Umleitung, Ravenkeeper-Registrierungen | korrekt | [Mayor](https://wiki.bloodontheclocktower.com/Mayor), [Recluse](https://wiki.bloodontheclocktower.com/Recluse) |
| Vergleich „tb-09-spion: Drunk, kein Saint“ | stimmt (Drunk als FT, Recluse, kein Saint) | 09-spieler.yaml |
| Quittierung tb-spy-saint | ehrlich: Shift −1,5 stimmt mit lints.yaml überein; Vergleichswerte z +0,56/P59 = alte SW-Fassung; Restrisiko benannt; geht auf Balance-Kritik Runde 1 zurück | data/scripts/trouble-brewing/lints.yaml, reviews/…/09-spieler.md |

**Urteil: BESTANDEN MIT ANMERKUNGEN.** watch_out präzisieren: „Tötet sich der Imp selbst, wird der Spy zum Imp, sofern er lebt – unabhängig von der Zahl der Lebenden.“
