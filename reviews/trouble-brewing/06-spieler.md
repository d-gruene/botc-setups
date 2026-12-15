# Prüfbericht Trouble Brewing – 6 Spieler

## Balance-Kritik

Kennzahlen (`python3 -m botc score`, Stand Branch `setups/trouble-brewing/06-10`, Commit 2f7b9a5): Einsteiger z=+1,27 / P10, Heiliger Giftmischer z=+0,20 / P49, Spion und Bürgermeister z=+0,91 / P99. `validate`: 0 Fehler, 0 Warnungen, Hinweis `tb-scarletwoman-small` bei der Einsteigervariante.

Rahmen bei 6 Spielern: Gut hat realistisch **zwei Hinrichtungen** (6 → Hinrichtung 5 → Nachttod 4 → Hinrichtung 3 → Nachttod 2), keine Minion-/Dämon-Info, keine Bluffs. Jeder Fehlgriff wiegt doppelt.

### tb-06-einsteiger – Kleine Runde, klare Signale – **OK MIT ANMERKUNGEN**
- **Gut optimal:** Empath (nur zwei Nachbarn, bei 2 Bösen unter 5 Mitspielern sehr aussagekräftig) und Washerwoman sind in Nacht 1 wahr, kein Gift. Der Monk rettet mit 1/4-Chance den Empath in Nacht 2. Gut kann an Tag 1 bereits eine fundierte Hinrichtung machen.
- **Böse optimal:** Imp und Scarlet Woman kennen sich nicht und haben keine Bluffs. Der Imp tötet in Nacht 2 den Empath, falls der sich geoutet hat. Die Scarlet Woman wirkt nur an Tag 1 (6 Lebende) oder an Tag 2, wenn Tag 1 niemand hingerichtet wurde. Ab der ersten Hinrichtung plus Nachttod leben nur noch 4, dann ist sie ein Minion ohne Fähigkeit.
- **Die Zahl unterschätzt Gut.** Die Heuristik gibt der Scarlet Woman volle `power 3`, obwohl sie bei 6 Spielern höchstens einen Tag lang etwas tut (siehe Hinweis-Lint ohne `shift`). Gefühlt ist das eher +1,5 als +1,27, also an der Obergrenze des Einsteigerprofils.
- **Butler tut praktisch nichts.** Er nimmt Gut bei nur 4 guten Spielern eine Fähigkeit weg, ohne Böse etwas zu geben. Lernziel „Stimmregeln“ ist schwach.
- **Tauschvorschlag:** **Butler → Recluse** (z=+0,91, P49, im Profil). Der Recluse kann für Empath als böse registrieren. Damit lernen Neulinge ganz ohne Gift, dass Infos mehrdeutig sein können, und Böse bekommt in Teensyville etwas Deckung. Den Hinweis aus den Bluff-Notizen („Butler ist als Bluff ungünstig“) entsprechend anpassen.

### tb-06-heiliger-giftmischer – Gift neben dem Heiligen – **ÜBERARBEITEN**
- **Widerspricht dem eigenen Wissensstand:** `knowledge/trouble-brewing.md` sagt ausdrücklich, dass der Saint bei 6 Spielern das Spiel sehr zufällig macht. Bei zwei Hinrichtungen und 1 Saint unter 5 Mitspielern ist die erste Fehlhinrichtung mit Wahrscheinlichkeit 1/4 sofort verloren statt „nur“ teuer.
- **Böse optimal:** Der Poisoner kennt den Imp nicht und vergiftet in Nacht 1 blind. Trotzdem hat Böse einen einfachen Plan: Der Imp claimt Washerwoman oder Chef und lenkt den Verdacht auf einen stillen Spieler. Wird der Poisoner vom Investigator gezeigt, opfert Böse ihn notfalls. Gut hat dann nur noch eine Hinrichtung, und der Saint steht weiter im Weg.
- **Gut optimal:** Investigator zeigt (mit Wahrscheinlichkeit ~4/5 unvergiftet) den Poisoner und einen Unschuldigen, der Empath grenzt ein, der Undertaker bestätigt ab Nacht 2 die erste Hinrichtung. Das ist viel Info, aber sie kommt zu spät: Die Undertaker-Info nach Tag 1 hilft nur noch für die letzte Hinrichtung.
- Spielt sich spürbar zufälliger als die Zahl (+0,20) vermuten lässt. Der Undertaker wacht in diesem Spiel höchstens ein- oder zweimal auf.
- **Tauschvorschlag:** **Saint → Recluse**: z=+0,56 (im Profil), aber Komplexität P88 > 80, also `P-COMPLEXITY` quittieren (Begründung: Teensyville-Spiel ist trotz Recluse kurz). Der Recluse verbiegt Investigator, Empath und Undertaker, ohne das Spiel per Zufall zu beenden. Alternative ohne Warnung: **Saint → Drunk** (`drunk_as: chef` oder `washerwoman`, z=+0,20, P49), dann löst der Hinweis `tb-drunk-poisoner` aus. Für 6 Spieler mit nur 3 Townsfolk halte ich das aber für zu hart für Gut. Bevorzugt: Recluse.

### tb-06-spion-und-buergermeister – Spion gegen Bürgermeister – **OK MIT ANMERKUNGEN**
- **Gut optimal:** Der Fortune Teller ist die einzige laufende Info, die Virgin bestätigt einen Townsfolk. Der echte Siegpfad ist der Mayor: Tag 3 mit 3 Lebenden ohne Hinrichtung gewinnt Gut, wenn vorher genau eine Hinrichtung stattfand. Gut spielt also auf „eine Hinrichtung, dann aussitzen“.
- **Böse optimal:** Der Spy kennt alles (inkl. Mayor, Virgin, Red Herring des FT), aber der Imp kennt den Spy nicht und hat keine Bluffs. Der Spy kann nur öffentlich Hinweise geben und riskiert dabei sich selbst. Der Imp tötet blind und trifft den Mayor mit 1/4. Dann entscheidet der **Storyteller** über die Umleitung.
- **Storyteller-Abhängigkeit:** In einem 6er-Spiel mit Mayor entscheidet die Umleitungsentscheidung des Storytellers praktisch allein über den Ausgang. Der Tipp „Red Herring nicht auf den Mayor“ reicht nicht; es fehlt eine Leitlinie, wann umgeleitet wird (z. B. höchstens einmal, nie auf den FT).
- **Der Spy ist hier schwächer als sonst.** Ohne Dämon-Info und ohne Gift ist sein Wissen kaum zu nutzen, und er hat bei 6 Spielern nur den FT zu verbiegen. Die Zahl (+0,91, leicht gut) halte ich für plausibel, eher noch etwas zu niedrig.
- Komplexität P99 entsteht vor allem aus Mayor (2) + Recluse (2) + Spy (2). Für einen 6er-Beutel stimmt das Gefühl „Experte“, weil wenig Info viel Bluffen bedeutet.
- Kein Tausch zwingend. Optional für mehr Böse-Druck: **Recluse → Drunk** (`drunk_as: empath`, z=+0,73, P88). Ein Drunk-Empath ist eine falsche „harte“ Info, die der Spy kennt und gezielt stützen kann.

### Feedback zur Heuristik
1. **Scarlet Woman bei 6 Spielern:** Der Lint `tb-scarletwoman-small` sollte einen `shift` bekommen (Vorschlag +1,0). Sonst zählt die SW in Teensyville gleich viel wie bei 12 Spielern.
2. **Saint nach Spielerzahl skalieren:** Bei 6 Spielern (zwei Hinrichtungen) ist `risk 3` zu niedrig. Vorschlag: Lint `tb-saint-tiny` (players_max 6, shift −1,0) oder `risk` gestaffelt.
3. **Spy ohne Minion-/Dämon-Info (≤6 Spieler):** Der Spy verliert seinen Hauptnutzen (Wissen an den Imp weitergeben). Vorschlag: Lint `tb-spy-tiny` mit shift +0,5.

## Regelprüfung

Geprüft am 2026-12-15 durch `regel-pruefer`, Stand Commit 2f7b9a5 (Branch `setups/trouble-brewing/06-10`). Quellen: offizielles Wiki, Seiten Imp, Scarlet_Woman, Spy, Fortune_Teller, Recluse, Mayor, Virgin, Butler, Poisoner, Investigator, Undertaker, Saint, Monk, Empath, Washerwoman. Nacht 1 mit `python3 -m botc nightorder` abgeglichen.

`validate -v`: 0 Fehler, 0 Warnungen. Ein Hinweis `tb-scarletwoman-small` bei tb-06-einsteiger, der nicht quittiert werden muss.

Basisverteilung für 6 Spieler: 3 Townsfolk / 1 Outsider / 1 Minion / 1 Demon. Kein Modifikator, 0 Traveller. Teensyville-Regel laut Wiki Imp: Bei sechs oder weniger Spielern bekommt der Dämon keine Bluffs und kennt seinen Minion nicht. Alle drei Varianten haben `bluffs.recommended: []` und keine Minion-/Dämon-Info in Nacht 1. Korrekt.

### tb-06-einsteiger – Kleine Runde, klare Signale

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 3/1/1/1 (washerwoman, empath, monk / butler / scarletwoman / imp): korrekt | player-counts.yaml |
| Teensyville: keine Bluffs, keine Böse-Info | korrekt | Wiki Imp („They do not start with bluffs, and they do not know who their Minion is.“) |
| bluffs.notes (Selbstwahl Ravenkeeper/Soldier, Butler im Spiel) | korrekt | – |
| rationale: Washerwoman/Empath ab Nacht 1, Monk ab Nacht 2 | korrekt | Wiki Washerwoman, Empath, Monk |
| rationale/watch_out SW: ≥5 Lebende unmittelbar vor dem Tod, typischerweise Tag 1, ab Tag 2 meist nicht mehr | korrekt (Tag 1: 6 Lebende; nach Hinrichtung Tag 1 und Kill Nacht 2: 4) | Wiki Scarlet Woman |
| first_night: Washerwoman → Empath → Butler | korrekt, entspricht `nightorder` | Wiki Butler („each night, including the first“) |
| watch_out Butler-Stimmregel, Monk nicht selbst ab Nacht 2 | korrekt | Wiki Butler, Monk |
| tips | keine Regelfehler | – |
| acknowledged_lints `[]` | korrekt (nur Hinweis) | validate |

**Urteil: BESTANDEN.**

### tb-06-heiliger-giftmischer – Gift neben dem Heiligen

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 3/1/1/1 (investigator, empath, undertaker / saint / poisoner / imp): korrekt | player-counts.yaml |
| Teensyville: keine Bluffs, Poisoner kennt Imp nicht | korrekt | Wiki Imp |
| first_night: Poisoner → Investigator → Empath | korrekt, Undertaker nicht in Nacht 1 | nightorder; Wiki Undertaker |
| watch_out Saint: Hinrichtung → Böse gewinnt, außer vergiftet | korrekt | Wiki Saint, Poisoner („a poisoned Saint is executed and dies, and the game continues“) |
| watch_out Investigator zeigt unvergiftet zwangsläufig den Poisoner | korrekt (kein Spy/Recluse im Spiel) | Wiki Investigator |
| watch_out Undertaker nur nach Hinrichtung | korrekt | Wiki Undertaker |
| tips „Den Poisoner nicht zu offensichtlich auf den Investigator lenken lassen“ | Anmerkung: Der Storyteller lenkt die Wahl des Poisoners nicht, sie ist Sache des Spielers. Missverständlicher Leitungshinweis. | Wiki Poisoner |
| tips „zwei Hinrichtungen bis zum Finale“ | korrekt (6 → 5 → 4 → 3) | – |
| acknowledged_lints `[]` | korrekt | validate |

**Urteil: BESTANDEN MIT ANMERKUNGEN.** Tipp umformulieren, z. B.: „Die Investigator-Info ist hier die stärkste; ist er vergiftet, eine plausible falsche Minion-Rolle oder ein plausibles Paar zeigen.“

### tb-06-spion-und-buergermeister – Spion gegen Bürgermeister

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 3/1/1/1 (fortuneteller, virgin, mayor / recluse / spy / imp): korrekt | player-counts.yaml |
| Teensyville; Spy erkennt den Imp erst im Grimoire | korrekt | Wiki Imp, Spy |
| bluffs.notes (Spy sieht ab Nacht 1 das Grimoire) | korrekt | Wiki Spy |
| rationale „Der Spy … kann als gut registrieren, der Recluse als böse – **beides verbiegt den Fortune Teller**“ | **FEHLER**: Der Fortune Teller fragt nur nach Dämon (bzw. Red Herring). Der Spy registriert höchstens als gut, Townsfolk oder Outsider, nie als Dämon. Seine Registrierung ändert eine FT-Antwort also nicht. Der Recluse verbiegt den FT, weil er als **Dämon** registrieren kann („böse“ allein reicht nicht). | Wiki Spy (Registrierung nur good/Townsfolk/Outsider), Wiki Fortune Teller („you learn if either is a Demon“; Recluse „may register as the Demon“) |
| first_night: Fortune Teller → Spy | korrekt | nightorder |
| watch_out Virgin/Spy, Mayor-Umleitung, Mayor-Sieg | korrekt | Wiki Virgin, Mayor |
| tips (Red Herring nicht auf den Mayor; Recluse sparsam) | keine Regelfehler; der Recluse ist für den FT relevant | Wiki Recluse |
| acknowledged_lints `[]` | korrekt | validate |

**Urteil: DURCHGEFALLEN.** Korrektur in `rationale`: „Der Spy kennt alles und kann als gut registrieren, der Recluse als böse – beides verbiegt den Fortune Teller.“ ersetzen durch z. B. „Der Spy kennt das Grimoire samt Red Herring und kann für die Virgin als Townsfolk registrieren; der Recluse kann für den Fortune Teller als Dämon registrieren und so ein falsches Ja erzeugen.“

### Vorschlag für regeldetails.md
- **Spy und Fortune Teller:** Der Spy registriert nie als Dämon. Seine Registrierung „als gut“ hat auf den Fortune Teller keine Wirkung, der nur nach Dämon/Red Herring fragt. Nur der Recluse (als Dämon) erzeugt ein falsches Ja. [Spy](https://wiki.bloodontheclocktower.com/Spy), [Fortune Teller](https://wiki.bloodontheclocktower.com/Fortune_Teller)

## Regelprüfung (Runde 2)

Geprüft am 2026-12-15 durch `regel-pruefer`, Stand Commit d3ea0be. Geprüft wurden die Korrekturen aus Runde 1 und alle geänderten oder neuen Aussagen. Quellen: offizielles Wiki, Seiten Recluse, Investigator, Undertaker, Spy, Fortune_Teller, Mayor.

`validate -v` (ganzer Ordner): 0 Fehler, 0 Warnungen. Ein Hinweis `tb-scarletwoman-small` bei tb-06-einsteiger, der nicht quittiert werden muss. Verteilung je Variante 3/1/1/1, kein Modifikator, 0 Traveller. Teensyville: keine Bluffs, keine Böse-Info. Nacht 1 entspricht `nightorder`.

### tb-06-einsteiger – Kleine Runde, klare Signale

Inhaltlich unverändert (nur Metriken). **Urteil: BESTANDEN.**

### tb-06-heiliger-giftmischer – Gift und Zwielicht (Saint → Recluse)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 3/1/1/1 (investigator, empath, undertaker / recluse / poisoner / imp): korrekt | player-counts.yaml |
| Korrektur Runde 1 (Tipp zum Poisoner-Ziel) | umgesetzt: „wird der Investigator vergiftet, eine glaubwürdige falsche Info wählen“ ist eine Storyteller-Entscheidung | Wiki Poisoner |
| rationale: Recluse kann als böse, Minion oder Dämon registrieren | korrekt | Wiki Recluse („might register as evil & as a Minion or Demon, even if dead“) |
| watch_out (neu): Recluse für Investigator, Empath, Undertaker, auch nach dem Tod | korrekt, alle drei im Spiel | Wiki Recluse (Beispiele Investigator, Empath, Undertaker; Tipps zum Tod), Wiki Undertaker (Tipps) |
| watch_out (unverändert, aber durch den Recluse jetzt falsch) „Der Investigator zeigt bei nur einem Minion – sofern er nicht vergiftet ist – **zwangsläufig den Poisoner**“ | **FEHLER**: Mit dem Recluse im Spiel darf der Storyteller ihn für den Investigator als Minion registrieren lassen, etwa „X oder Recluse ist der Poisoner“. Der Poisoner ist dann nicht unter den beiden. Die Aussage widerspricht auch der neuen Recluse-Zeile direkt darunter. | Wiki Investigator (Beispiel: „Here, the Recluse is registering as a Minion—in this case, the Poisoner.“), Wiki Recluse |
| Bluff-Notiz (Washerwoman/Chef) | nicht im Spiel, gut: korrekt | – |
| Titel/ID | Anmerkung: Die ID `tb-06-heiliger-giftmischer` nennt noch den Saint, der nicht mehr im Beutel ist. Das ist kein Regelfehler. Ob die ID stabil bleiben soll, entscheidet der Designer. | – |
| acknowledged_lints `[]` | korrekt | validate |

**Urteil: DURCHGEFALLEN.** Korrektur in `watch_out`: „Der Investigator zeigt bei nur einem Minion – sofern er nicht vergiftet ist – zwangsläufig den Poisoner (plus einen anderen Spieler).“ ersetzen durch z. B. „Der Investigator zeigt unvergiftet den Poisoner oder – wenn der Recluse als Minion registriert – den Recluse als Poisoner (jeweils plus einen anderen Spieler).“

### tb-06-spion-und-buergermeister – Spion gegen Bürgermeister

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Korrektur Runde 1 (rationale Spy/Recluse/FT) | umgesetzt. Der Spy sieht die Reminder-Token im Grimoire, also auch den Red Herring. Für die Virgin darf er als Townsfolk registrieren. Der Recluse kann für den FT als Dämon registrieren. | Wiki Spy („the Fortune Teller's red herring“), Wiki Fortune Teller, Wiki Recluse |
| tips (neu): Mayor-Umleitungen nach festen Grundsätzen | Leitungshinweis, betrifft nur eine Storyteller-Entscheidung: korrekt | Wiki Mayor |

**Urteil: BESTANDEN.**

### Vorschlag für regeldetails.md
- **Rollentausch macht alte Aussagen falsch:** Kommt ein Recluse oder Spy hinzu, müssen Sätze wie „der Investigator zeigt zwangsläufig den Minion“ oder „alle Infos sind wahr“ erneut geprüft werden. Der Recluse kann für den Investigator als Minion registrieren. [Investigator](https://wiki.bloodontheclocktower.com/Investigator), [Recluse](https://wiki.bloodontheclocktower.com/Recluse)

## Regelprüfung (Runde 3)

Geprüft: nur die Änderungen aus Commit 3d1969b. `python3 -m botc validate ../setups/trouble-brewing -v`: 0 Fehler, 0 Warnungen.

### tb-06-gift-und-zwielicht – Gift und Zwielicht

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| ID `tb-06-heiliger-giftmischer` → `tb-06-gift-und-zwielicht` | umgesetzt, passt zum Titel und zum Beutel (kein Saint mehr). Die alte ID steht nur noch in älteren Prüfberichten (historisch, kein Fehler). | – |
| watch_out „Der Investigator zeigt unvergiftet den Poisoner oder – wenn der Recluse als Minion registriert – den Recluse als Poisoner (jeweils plus einen anderen Spieler)“ | korrekt, aber zu eng formuliert (Anmerkung): Welche Minion-Rolle der Recluse für den Investigator registriert, entscheidet der Storyteller. Die Recluse-Seite zeigt den Recluse als Scarlet Woman. Es muss also nicht der Poisoner sein. Der alte Fehler („zwangsläufig den Poisoner“) ist behoben. | Wiki Investigator (Recluse-Beispiel), Wiki Recluse (Beispiel und How to Run) |

**Urteil: BESTANDEN MIT ANMERKUNGEN.** Optional präziser: „… oder – wenn der Recluse als Minion registriert – den Recluse als eine Minion-Rolle nach Wahl des Storytellers (meist der Poisoner) …“.
