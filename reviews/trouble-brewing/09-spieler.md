# Prüfbericht Trouble Brewing – 9 Spieler

## Balance-Kritik

Kennzahlen (`python3 -m botc score`): Einsteiger z=+1,14 / P30, Spion z=+0,05 / P71, Gift und Gin z=−0,31 / P71.
`validate`: 0 Fehler, 0 Warnungen. Die Zahlen sind für die Varianten 1 und 3 ungefähr plausibel, für Variante 2 halte ich sie für falsch (siehe unten).

### tb-09-einsteiger – Lernrunde mit Sicherheitsnetz – **OK MIT ANMERKUNGEN**
- **Gut optimal:** Bis Tag 2 hat Gut zwei Empath-Zahlen, zwei Fortune-Teller-Prüfungen, einen Washerwoman-Treffer und ab Nacht 2 den Undertaker, der jede Hinrichtung bestätigt. Gift gibt es nicht, also ist das echte Info, die sich gegenseitig stützt. Der Monk hält den Empath realistisch eine Nacht länger am Leben. Gut ist klar Favorit. Das ist für eine Lernrunde gewollt und entspricht fast genau dem TPI-Startbeutel (z ≈ +1,1 als Eichanker).
- **Böse optimal:** Der Imp tötet in Nacht 2 den Empath (oder den FT, falls der sich geoutet hat) und blufft Ravenkeeper. Die Scarlet Woman claimt Librarian („einer von A/B ist Recluse“) und schiebt Verdacht auf den echten Recluse, der für FT/Empath ohnehin böse aussehen kann. Ins Finale kommt Böse fast nur über das Sicherheitsnetz: Imp früh hinrichten lassen, SW übernimmt, oder Starpass auf die SW. Damit braucht Gut praktisch zwei Dämonen-Treffer bei etwa vier Hinrichtungen (9 → Finale). Das ist knapp, aber fair.
- **Rolle, die kaum etwas tut:** Der Drunk-Chef liefert genau eine falsche Zahl in Nacht 1 und ist danach ein Vanilla-Spieler. Der versprochene Lerneffekt („Infos können irren“) kommt nur, wenn die Zahl einer anderen Info sichtbar widerspricht, und das passiert bei einer Chef-Zahl selten. Besser wäre `drunk_as: undertaker` (falsche Info jede Nacht, die gegen eine reale Hinrichtung prüfbar ist). Dafür müsste der echte Undertaker raus, z. B. durch den Chef ersetzt werden.
- **Fehlender Storyteller-Hinweis mit großer Wirkung:** Wird der Recluse hingerichtet, darf der Undertaker eine Minion- oder Dämonrolle sehen (z. B. „Imp“). In einer Einsteigerrunde bricht das sofort die Glaubwürdigkeit der Undertaker-Info und kann ein falsches „Dämon tot“-Gefühl erzeugen. Der Hinweis gehört in `watch_out`. Dagegen ist die Washerwoman im Recluse-Hinweis fehl am Platz: Sie zeigt einen Townsfolk, und der Recluse registriert nicht als Townsfolk.
- **Bluffs:** Mit Investigator sagt der Imp „einer von X/Y ist die Scarlet Woman“ und kann damit seine eigene SW belasten. Für Neulinge ist Soldier oder Ravenkeeper sicherer. Vorschlag: `recommended: [librarian, ravenkeeper, soldier]`, Investigator als Alternative.

### tb-09-spion – Der Spion im Grimoire – **ÜBERARBEITEN**
- **Gut hat nach Nacht 1 keine laufende Information.** Librarian, Investigator und Chef wirken nur in Nacht 1, Virgin nur einmal und der Ravenkeeper nur bei einem Nachttod. Es gibt keinen Empath, keinen Fortune Teller und keinen Undertaker. Ab Tag 2 diskutiert Gut nur noch über die drei Nacht-1-Infos von Tag 1, und die Spy- und Recluse-Registrierung kann jede davon verbiegen.
- **Böse optimal, der Spy macht drei gute Rollen praktisch wertlos:** Er kennt den **Saint** und kann Gut gezielt auf ihn lenken. Das ist ein sauberer Sofortsieg, und der Imp kann den Saint sogar mit seinem Empath-Bluff „bestätigen“. Er kennt den **Ravenkeeper**, also tötet der Imp ihn nachts nie: Die Rolle tut nichts. Er kennt die **Virgin**, also nominiert Böse sie nie. Der Hinweis in der rationale, dass die Virgin den Spy enttarnen kann, greift deshalb nicht: Der Spy läuft nicht in diese Falle. Dazu baut Böse mit dem Grimoire perfekte Washerwoman- und Empath-Bluffs, die mit den echten Claims übereinstimmen.
- **Gut optimal:** Am besten ist ein früher Virgin-Test durch einen Townsfolk (bestätigt zwei Spieler), dann Librarian + Investigator kreuzen. Mit der Recluse-Registrierung und dem „Spy registriert als Outsider“ bleibt aber jede Paarung doppelt deutbar. Gut findet den Dämon realistisch nur über Abstimmungsverhalten. Hinzu kommt bei jeder Hinrichtung ein ~1/7-Risiko, den Saint zu treffen, und das gezielt verstärkt durch einen allwissenden Spy.
- **Mein Urteil: deutlich böse-lastig, nicht ausgeglichen (z=+0,05).** Die Aussage aus *Behind the Curtain #7*, der Spy sei schwächer als der Poisoner, gilt für den Normalfall. Hier trifft der Spy auf lauter Rollen, die von Unwissen bei Böse leben (Ravenkeeper, Virgin, Saint).
- **Tauschvorschlag (geprüft mit einer temporären Kopie, die Setup-Datei bleibt unverändert):**
  1. **Ravenkeeper → Empath** und die Bluffs auf `[washerwoman, ravenkeeper, soldier]` umstellen (Empath ist dann im Spiel). Ergebnis: z=+0,41 (leicht gut-lastig), passt ins Profil „fortgeschritten“, valide. Damit hat Gut eine laufende Infoquelle, die der Imp mit einem Kill bezahlen muss.
  2. Zusätzlich oder alternativ **Saint → Drunk** (z. B. `drunk_as: undertaker`). Nach *Behind the Curtain #7* und `knowledge/trouble-brewing.md` funktioniert der Spy am besten mit Recluse + Drunk, und der Spy kann den Saint nicht mehr als Waffe nutzen. Mit Tausch 1 ergibt das z=+0,78, knapp über dem Profilrand, braucht also eine Begründung. Die Variante Saint → Butler liefert z=+1,14, das ist laut Heuristik zu gut-lastig für „fortgeschritten“, obwohl ich das Spiel dann als fair einschätzen würde (siehe Feedback).
- Die Komplexität P71 ist identisch mit der Expertenvariante. Gefühlt ist die Storyteller-Last hier sogar höher (doppelte Registrierung Spy/Recluse auf drei Nacht-1-Infos plus die Virgin-Grenzfrage).

### tb-09-gift-und-gin – Gift und Gin – **OK MIT ANMERKUNGEN** (eher böse-lastig als z=−0,31)
- **Gut optimal:** Echte Info liefern nur Chef (Nacht 1) und Fortune Teller. Der „Empath“ ist der Drunk. Bis Tag 2 hat Gut eine Chef-Zahl, höchstens zwei FT-Prüfungen und falsche Empath-Zahlen. Den Dämon findet Gut realistisch so: FT-Ergebnisse mit dem Chef kreuzen, dann einen gezielten Slayer-Schuss abgeben, oder als Rückfallplan den Mayor ins Finale mit drei Spielern bringen.
- **Böse optimal:** Nacht 1 vergiftet der Poisoner den FT oder Chef. Ab Nacht 2 tötet der Imp den FT, und der Poisoner hält sich für den Slayer bereit. Mayor und Soldier verschwenden Imp-Kills nur, solange Böse sie nicht kennt. Ein Poisoner auf den Soldier plus Kill löst das. Die gefährlichste Waffe für Böse sitzt aber auf der guten Seite: Der **Drunk-Empath** ist die Infoquelle, der Gut am meisten vertraut, und seine Zahlen legt der Storyteller fest. Er kann Gut damit direkt auf den Saint lenken. Das widerspricht dem eigenen Tipp, den Druck auf den Saint nicht künstlich zu erhöhen. Der Storyteller braucht hier eine klare Leitlinie, z. B. „Drunk-Empath-Zahlen nie so wählen, dass sie allein den Saint belasten“.
- **Rolle, die kaum etwas tut:** Der Soldier ist in einem informationsarmen Beutel vor allem ein Kill-Schwamm. Wertvoll wäre er nur, wenn er sich outen dürfte, aber das lädt den Poisoner ein. Gut fehlt hier Information, nicht Schutz.
- **Tauschvorschlag:** **Soldier → Undertaker**, Soldier wandert in die `alternatives` der Bluffs. Gut bekommt eine zweite laufende Infoquelle, die eine Saint-Hinrichtung zwar nicht verhindert, aber den Drunk-Empath und Fehlschüsse aufdeckt. Die Heuristik ändert sich dadurch **nicht** (z bleibt −0,31, siehe Feedback), mein Urteil verschiebt sich von „eher böse“ zu „ausgeglichen“.
- Spielgefühl: Die Variante unterscheidet sich klar von den anderen beiden (Gift plus Siegbedingungen statt reiner Infojagd). Das ist gut so.

### Abwechslung
- Die Varianten fühlen sich spürbar unterschiedlich an (Nacht-Info / Grimoire-Bluff / Gift + Endspiel). Gemeinsam haben sie: FT und Drunk (V1/V3), Recluse (V1/V2), Saint und Chef (V2/V3). Der Imp ist in TB unvermeidlich. Bei zwei der drei Varianten den Saint zu nutzen, ist für 9 Spieler viel Sofortniederlagen-Risiko.
- Benachbarte Spielerzahlen (08/10) gibt es noch nicht, ein Vergleich über Spielerzahlen hinweg ist also nicht möglich. Bei 10 Spielern (0 Basis-Outsider) sollte der Designer nicht wieder Empath + FT + Recluse/Drunk + SW wählen.

### Feedback zur Heuristik
1. **Keine Interaktion Spy × „Wissen über gute Rollen“.** Der Spy entwertet Rollen, deren Stärke auf Unwissen von Böse beruht: Ravenkeeper (wird nie nachts getötet), Virgin (wird nie von Böse nominiert) und vor allem den Saint (wird gezielt hingerichtet). Vorschlag für einen Lint `tb-spy-saint` (hint, shift ≈ −1,5) und evtl. `tb-spy-ravenkeeper` (shift ≈ −0,5). Der bestehende Lint `tb-spy-no-misdirect` geht nur in die Gegenrichtung.
2. **`tb-low-info` zählt Virgin und Ravenkeeper als volle Info.** Variante 2 hat formal 5 Inforollen, aber 0 mit wiederholter Info. Vorschlag: einen zweiten Lint `tb-no-repeating-info` (warning, wenn keine von empath/fortuneteller/undertaker im Spiel ist).
3. **Additive Gewichte ohne abnehmenden Grenznutzen:** Soldier (protection 1 + utility 1) und Undertaker (info 2) sind gleich viel wert. In einem infoarmen Beutel ist eine weitere Inforolle aber deutlich mehr wert als ein weiterer Schutz. Denkbar wäre ein Bonus oder Malus nach der Zahl laufender Inforollen.
4. **Butler gegen Saint:** Saint −3 gegen Butler −1 macht den Butler-Tausch in Variante 2 rechnerisch zu gut-lastig (+1,14). Nach meiner Einschätzung wäre Spy + Butler + Recluse mit nur einer laufenden Inforolle eher ausgeglichen. Das Risiko des Saint sollte vielleicht nach Infodichte skaliert werden: Mit wenig Info wird zufälliger hingerichtet, und der Saint ist gefährlicher.
5. Der Drunk wird nur als `misinfo` von Böse gezählt. Wie stark er wirkt, hängt aber von seiner Scheinrolle ab (Drunk-Empath ≫ Drunk-Chef). Vorschlag: den misinfo-Wert des Drunk von der Gewichtung von `drunk_as` abhängig machen (z. B. `misinfo = info(drunk_as)`).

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
