# Prüfbericht Trouble Brewing – 8 Spieler

## Balance-Kritik

Kennzahlen (`python3 -m botc score`, Branch `setups/trouble-brewing/06-10`): Einsteiger z=+1,14 / P9, Heilig und vergiftet z=+0,07 / P42, Spion und Säufer z=+0,78 / P81. `validate`: 0 Fehler, 0 Warnungen.

Rahmen bei 8 Spielern: 5/1/1/1, drei Hinrichtungen bis zum Finale (8 → 7 → 6 → 5 → 4 → 3; Finale an Tag 4 mit 3 Lebenden je nach Tempo).

### tb-08-einsteiger – Die Jungfrau und der Butler – **OK MIT ANMERKUNGEN**
- **Gut optimal:** Investigator zeigt die Scarlet Woman und einen Unschuldigen, Empath jede Nacht, Undertaker nach jeder Hinrichtung, die Virgin bestätigt beim ersten Nominieren einen Townsfolk (und richtet bei einem Townsfolk-Nominierer sofort hin). Alles wahr, kein Gift.
- **Böse optimal:** Der Imp tötet in Nacht 2 den Empath (Monk-Schutz 1/6). Die SW sitzt im Investigator-Paar und muss sich verteidigen, z. B. mit einem Washerwoman-Claim auf ihren Paar-Partner. Gefährlichste Waffe für Böse: Gut richtet die vom Investigator gezeigte SW zu früh hin und verliert damit eine Hinrichtung.
- **Virgin für Neulinge riskant:** Die erste Nominierung durch einen Townsfolk endet sofort mit einer Hinrichtung, ohne Abstimmung. Neulinge nominieren die Virgin oft aus Versehen oder zum Testen. Die Tipps erklären die Regel, aber nicht, dass dadurch die Tageshinrichtung verbraucht ist. In `watch_out` ergänzen.
- **Butler tut nichts** (wie bei 06). Zweimal Butler in Einsteigervarianten von 06 und 08 ist eher Füllmaterial als Lernziel.
- **Tauschvorschlag (Abwechslung, optional):** **Empath → Chef**, Bluff `chef` durch `empath` ersetzen: z=+0,78, P9, im Profil. Damit ist 08 die zweite Einsteigervariante ohne Empath, und Investigator + Chef liefern eine schöne Nacht-1-Kreuzung. Die Bewertung „gut-lastig, aber für Neulinge in Ordnung“ bleibt.

### tb-08-heilig-und-vergiftet – Heilig und vergiftet – **OK MIT ANMERKUNGEN**
- **Gut optimal:** Washerwoman, Chef und Empath liefern drei Nacht-1-Infos, von denen eine vergiftet sein kann. Der Ravenkeeper bestraft einen Imp, der blind tötet. Der Slayer schießt, sobald zwei Quellen übereinstimmen.
- **Böse optimal:** Der Poisoner vergiftet in Nacht 1 den Empath (wahrscheinlichster Spieler mit lauter Info) und verschiebt so den Verdacht. Der Imp claimt Undertaker oder Monk. Bester Siegpfad: eine vergiftete Info bringt Gut dazu, den Saint hinzurichten. Ab Nacht 2 hält der Poisoner den mutmaßlichen Slayer vergiftet.
- Ausgeglichen, wie die Zahl sagt (z≈0). Beide Seiten haben ein Sofortsieg-Werkzeug (Slayer bzw. Saint).
- **Hauptkritik ist die Abwechslung:** Saint + Slayer + Poisoner + Chef steht fast genauso in `tb-09-gift-und-gin` (benachbarte Spielerzahl). Saint + Poisoner steht zusätzlich in `tb-06-heiliger-giftmischer`. Wer 8 und 9 im Wechsel spielt, sieht dieselbe Spielidee.
- **Tauschvorschlag:** **Slayer → Virgin** (z=+0,07 unverändert, P42). Saint + Virgin ist eine eigene, spannende Kombination: Ein Townsfolk kann sich über die Virgin bestätigen und so Kandidaten ausschließen, während der Saint die Hinrichtungen bremst. 09 behält dann allein die Slayer-Idee.

### tb-08-spion-und-saeufer – Spion und Säufer – **OK MIT ANMERKUNGEN**
- **Gut optimal:** Librarian zeigt den Drunk (oder den als Outsider registrierenden Spy) und kann damit den falschen Investigator entlarven. Empath und Undertaker sind die laufenden Infos. Mayor-Finale als Rückfallplan.
- **Böse optimal:** Der Spy kennt den Drunk und alle Rollen. Er sagt dem Imp, dass Soldier und Mayor schlechte Ziele sind und der Empath das beste. Der Imp tötet ab Nacht 2 gezielt den Empath, danach den Undertaker. Der Spy claimt eine zum Drunk-Investigator passende Rolle und stützt dessen Fehlinfo.
- **Soldier ist gegen den Spy praktisch tot:** Der Imp greift ihn nie an, also schützt er nichts. Das gleiche Problem wie beim Ravenkeeper (Lint `tb-spy-ravenkeeper`), aber ohne Lint.
- **Mayor-Gefühl:** Der Spy kennt den Mayor, Böse treibt ihn tagsüber in die Hinrichtung statt ihn nachts anzugreifen. Der Mayor ist damit schwächer, als die Heuristik (`utility 2`) annimmt.
- Unterm Strich halte ich die Variante für ungefähr ausgeglichen, nicht leicht gut-lastig (+0,78): zwei tote/geschwächte Rollen (Soldier, Mayor) gegen einen Librarian, der den Drunk findet.
- **Tauschvorschlag:** **Soldier → Monk** (z=+0,78, P81, unverändert). Der Monk-Schutz ist auch mit Spy-Wissen wirksam, weil der Spy das Monk-Ziel erst nach dem Kill im Grimoire sieht. Nicht empfohlen: Mayor → Slayer oder Virgin (P42, `P-COMPLEXITY` für experte), siehe Feedback.

### Feedback zur Heuristik
1. **Spy × Soldier:** analog zu `tb-spy-ravenkeeper` einen Lint `tb-spy-soldier` (shift −0,5) anlegen.
2. **Komplexität treibt die Rollenwahl:** Ohne Mayor fällt diese Variante von P81 auf P42 und wäre für „experte“ unzulässig. Die Komplexität hängt fast nur an Mayor/Recluse/Spy/Poisoner (je 2). Deshalb steht der Mayor in **allen fünf** Experten-Varianten 06–10. Das ist ein Artefakt der Gewichte, keine Designidee. Vorschlag: Experten-Komplexität eher über Interaktionen messen (Spy + Drunk, Poisoner + Slayer, Registrierung) oder die Profilgrenze senken.

## Regelprüfung

Geprüft am 2026-12-15 durch `regel-pruefer`, Stand Commit 2f7b9a5. Quellen: offizielles Wiki, Seiten Virgin, Butler, Scarlet_Woman, Investigator, Saint, Slayer, Poisoner, Ravenkeeper, Drunk, Spy, Librarian, Mayor, Undertaker, Empath. Nacht 1 mit `nightorder` abgeglichen.

`validate -v`: 0 Fehler, 0 Warnungen, 0 Hinweise.

Basisverteilung für 8 Spieler: 5 Townsfolk / 1 Outsider / 1 Minion / 1 Demon. Kein Modifikator, 0 Traveller.

### tb-08-einsteiger – Die Jungfrau und der Butler

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5/1/1/1 (investigator, empath, undertaker, monk, virgin / butler / scarletwoman / imp): korrekt | player-counts.yaml |
| Bluffs washerwoman, chef, ravenkeeper (+ soldier) | nicht im Spiel: korrekt | – |
| first_night: Minion-/Dämon-Info → Investigator → Empath → Butler | korrekt | nightorder |
| watch_out Virgin: nur erste Nominierung, nur Townsfolk-Nominierer | korrekt | Wiki Virgin |
| watch_out Investigator zeigt die SW | korrekt (nichts im Spiel beeinträchtigt ihn) | Wiki Investigator |
| watch_out SW, Butler | korrekt | Wiki Scarlet Woman, Butler |
| acknowledged_lints `[]` | korrekt | validate |

**Urteil: BESTANDEN.**

### tb-08-heilig-und-vergiftet – Heilig und vergiftet

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5/1/1/1 (washerwoman, chef, empath, ravenkeeper, slayer / saint / poisoner / imp): korrekt | player-counts.yaml |
| Bluffs investigator, monk, undertaker (+ soldier) | nicht im Spiel: korrekt | – |
| rationale: Poisoner entschärft den Slayer | korrekt | Wiki Slayer, Poisoner |
| first_night: Poisoner → Washerwoman → Chef → Empath | korrekt | nightorder |
| watch_out Saint (außer vergiftet), Slayer vergiftet, Ravenkeeper vergiftet „falsche Rolle“ | korrekt | Wiki Saint, Poisoner, Slayer |
| acknowledged_lints `[]` | korrekt | validate |

**Urteil: BESTANDEN.**

### tb-08-spion-und-saeufer – Spion und Säufer

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5/1/1/1 (librarian, empath, undertaker, soldier, mayor / drunk / spy / imp): korrekt | player-counts.yaml |
| `drunk_as: investigator` | nicht im Spiel, kein Bluff: korrekt | Wiki Drunk |
| Bluffs washerwoman, chef, ravenkeeper (+ monk) | nicht im Spiel, nicht die Drunk-Scheinrolle: korrekt | – |
| rationale: Librarian kann den Drunk finden, Spy darf als Outsider registrieren | korrekt | Wiki Librarian, Spy |
| first_night: Minion-/Dämon-Info → Librarian → Drunk (als Investigator) → Empath → Spy | korrekt | nightorder; Wiki Drunk |
| watch_out Drunk, Spy/Librarian, Mayor, Spy sieht den Drunk | korrekt | Wiki Drunk, Spy, Mayor |
| acknowledged_lints `[]` | korrekt | validate |

**Urteil: BESTANDEN.**

## Regelprüfung (Runde 2)

Geprüft am 2026-12-15 durch `regel-pruefer`, Stand Commit d3ea0be. In Runde 1 hatten alle Varianten bestanden. Geprüft wurden nur die Änderungen. Quellen: offizielles Wiki, Seiten Virgin, Chef, Monk, Drunk, Spy.

`validate -v`: 0 Fehler, 0 Warnungen, 0 Hinweise. Verteilung je Variante 5/1/1/1, kein Modifikator, 0 Traveller. Nacht 1 entspricht `nightorder`.

### tb-08-einsteiger – Die Jungfrau und der Butler (Empath → Chef)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5/1/1/1 (investigator, chef, undertaker, monk, virgin / butler / scarletwoman / imp): korrekt | player-counts.yaml |
| Bluffs washerwoman, empath, ravenkeeper (+ soldier) | nicht im Spiel, gut: korrekt | – |
| first_night: Minion-/Dämon-Info → Investigator → Chef → Butler | korrekt | nightorder |
| watch_out (neu) „Virgin-Falle: … sofort hingerichtet – das ist die Hinrichtung des Tages; … danach niemand mehr hingerichtet werden kann“ | korrekt. Die Bedingung „erste Nominierung“ steht in der Zeile davor. Gift oder Drunk gibt es nicht im Beutel. | Wiki Virgin („End the nomination process and proceed to the night phase. (No one else can be executed today.)“) |
| rationale: Investigator und Chef geben klare Hinweise | korrekt (kein Spy/Recluse/Gift) | – |

**Urteil: BESTANDEN.**

### tb-08-heilig-und-vergiftet

Inhaltlich unverändert (nur Metriken). **Urteil: BESTANDEN.**

### tb-08-spion-und-saeufer – Spion und Säufer (Soldier → Monk)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5/1/1/1 (librarian, empath, undertaker, monk, mayor / drunk / spy / imp): korrekt | player-counts.yaml |
| `drunk_as: investigator` | nicht im Spiel, kein Bluff: korrekt | Wiki Drunk |
| Bluffs washerwoman, chef, ravenkeeper (+ soldier) | nicht im Spiel, nicht die Drunk-Scheinrolle: korrekt | – |
| rationale: „Empath und Undertaker sind die einzigen laufenden Infos“ | korrekt (Monk ist Schutz, Drunk-Investigator nur Nacht 1) | – |
| first_night ohne Monk | korrekt (Monk ab Nacht 2) | Wiki Monk |

**Urteil: BESTANDEN.**


---

# Ergänzung 2026-12-15: drei weitere Varianten (Runde 1)

## Balance-Kritik (Ergänzung: neue Varianten)

Kennzahlen: `cd tools && python -m botc score ../setups/trouble-brewing/08-spieler.yaml`

### tb-08-gift-im-tee (einsteiger) – z = +1,18, P32
- **Gut optimal:** Washerwoman, Librarian (bestätigt den Butler), Empath und Fortune Teller liefern bis Tag 2 genug, um bei nur zwei Bösen den Kreis auf 2–3 Verdächtige einzugrenzen. Ein vergiftetes Ergebnis pro Nacht reicht dagegen nicht.
- **Böse optimal:** Poisoner in Nacht 1 auf Empath oder Fortune Teller, Imp blufft Chef („0“ ist bei zwei Bösen fast immer plausibel) und tötet in Nacht 2 den Fortune Teller. Gewinnt realistisch nur über einen Fehlgriff von Gut. Für eine Lernrunde ist das in Ordnung.
- **Widerspruch zur Begründung:** „Keine Rolle beendet das Spiel abrupt“ stimmt nur für Rollen-Fähigkeiten. Ohne Scarlet Woman endet das Spiel mit der ersten Hinrichtung des Imp, bei dieser Infodichte oft schon an Tag 1 oder 2. Für Neulinge kann das ähnlich abrupt wirken wie ein Slayer-Treffer. In den storyteller_notes erwähnen.
- Gegenüber tb-08-einsteiger eigenständig (Jaccard 0,17; Poisoner statt Scarlet Woman, andere Infos). Der Butler ist aber wieder der einzige Outsider, wie in tb-08-einsteiger. Siehe Block-Bericht (Butler ist die Lieblingsrolle des Blocks).
- **Urteil: OK MIT ANMERKUNGEN**

### tb-08-letzte-kugel (fortgeschritten) – z = +0,46, P32
- Gegenüber tb-08-heilig-und-vergiftet ist sie im Spielgefühl ausreichend eigenständig: dort Gift und Saint-Risiko, hier keine aktive Fehlinformation und die Scarlet Woman als Erbin. Jaccard 0,27; gemeinsam sind Washerwoman, Ravenkeeper und Slayer. Der knappe Abstand ist ein Abstand der Kennzahlen (beide P32), nicht der Idee.
- **Schwach an Info:** In Nacht 1 wacht von Gut nur die Washerwoman auf. Laufende Info gibt es nur über den Undertaker nach Hinrichtungen und den Ravenkeeper beim Nachttod. Der Slayer schießt deshalb an Tag 1 bis 2 praktisch auf Verdacht. Böse muss dafür nur ruhig bleiben.
- **Böse optimal:** Imp blufft Monk oder Soldier und tötet in Nacht 2 den Undertaker. Danach hat Gut nur noch die Washerwoman-Info und den Ravenkeeper. Die Scarlet Woman fängt einen frühen Slayer-Treffer ab, der Undertaker sieht Slayer-Tode nicht. Gut erfährt also nicht einmal, dass der Schuss getroffen hat.
- **Wiederholung im Block:** Das Konzept „Slayer gegen Scarlet Woman, entscheidend ist der Zeitpunkt des Schusses“ und der Kern Washerwoman/Undertaker/Ravenkeeper/Slayer/Scarlet Woman kehren in tb-10-kopfgeld fast wortgleich wieder.
- Ein Probetausch Undertaker gegen Empath (laufende Nacht-Info für den Slayer) ergibt z = +0,82 und liegt damit über dem Profil fortgeschritten (≤ 0,75). Ich empfehle ihn deshalb nicht. Die Infoarmut ist hier Teil der Idee. Dann sollte aber tb-10-kopfgeld sich stärker absetzen (siehe balance-10).
- **Urteil: OK MIT ANMERKUNGEN**

### tb-08-baron-und-gefolge (experte) – z = −1,17, P71
- Die Verteilung 3/3/1/1 ist korrekt. Die Idee (Zählarbeit: Butler und Recluse outen sich, der Drunk hält sich für den Empath, also muss genau ein Townsfolk-Claim falsch sein) ist für Experten reizvoll und unterscheidet sich klar von tb-08-spion-und-saeufer.
- **Böse optimal:** Imp blufft Librarian (bei drei Outsidern kaum zu widerlegen), der Baron blufft Monk oder Soldier. Der Imp tötet in Nacht 2 den Fortune Teller. Danach bleiben Gut die Chef-Zahl (eventuell durch den Recluse verzerrt), der Undertaker und falsche Empath-Zahlen. Kein Schutz im Spiel.
- **Gut optimal:** Böse besteht nur aus zwei Spielern, die Outsider melden sich wahrscheinlich ehrlich. Das Zählargument kann einen Bluffer früh überführen. Ich halte das Spiel für weniger böse-lastig, als z = −1,17 sagt: Der Baron selbst tut nichts, und bei nur zwei Bösen reicht eine geglückte Zählung.
- **Titel:** „Der Baron und sein Gefolge“ ist fast identisch mit tb-11-barons-gefolge („Des Barons Gefolge“) und klingt wie tb-13-gift-und-gefolge („Gift und Gefolge“). Umbenennen, z. B. „Zählappell“.
- Der Butler steht in 6 von 9 Baron-Beuteln des Blocks (Block-Bericht). Hier ist er austauschbar; mit dem Saint statt Butler wäre das Zählen riskanter. Das ist aber kein Muss.
- **Urteil: OK MIT ANMERKUNGEN** (Titel ändern)

### Feedback zur Heuristik
- Der Baron hat `power: 1`, die Heuristik zieht aber über die fehlenden Townsfolk-Werte stark ab. Bei 8 Spielern mit nur zwei Bösen sehe ich das Zählargument von Gut als echten Gegenwert, den die Heuristik nicht abbildet.


## Regelprüfung (Ergänzung: neue Varianten)

Geprüft: `tb-08-gift-im-tee`, `tb-08-letzte-kugel`, `tb-08-baron-und-gefolge` (Status `entwurf`).
Befehl: `cd tools && python -m botc validate ../setups/trouble-brewing/08-spieler.yaml -v` → 0 Fehler, 0 Warnungen, keine Hinweise zu den neuen Varianten.
Basisverteilung 8 Spieler: 5 TF / 1 OS / 1 M / 1 D (Wiki „Setup“). Traveller: 0 (unter 16 Spielern).

### tb-08-gift-im-tee – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5/1/1/1, kein Modifikator – korrekt | data/rules/player-counts.yaml |
| Bluffs | chef, soldier, ravenkeeper – nicht im Spiel, gut | validate |
| Nacht 1 | Poisoner → Washerwoman → Librarian → Empath → FT → Butler – korrekte Reihenfolge, Monk korrekt nicht in N1 | regeldetails.md |
| Butler wacht jede Nacht inkl. N1 | korrekt | [Butler](https://wiki.bloodontheclocktower.com/Butler) |
| Red Herring fest für das ganze Spiel | korrekt | [Fortune Teller](https://wiki.bloodontheclocktower.com/Fortune_Teller) |
| Imp-Selbstmord → Poisoner wird Imp, Gift endet | korrekt (einziger Minion) | [Imp](https://wiki.bloodontheclocktower.com/Imp) |
| Poisoner-Tipps | steuern nur die Info, die der ST ohnehin festlegt – korrekt | regeldetails.md |

### tb-08-letzte-kugel – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5/1/1/1 – korrekt | – |
| Bluffs | monk, soldier, empath – nicht im Spiel | validate |
| Nacht 1 | nur Minion-/Dämon-Info und Washerwoman – korrekt | – |
| Slayer auf Recluse | ST darf Recluse als Dämon registrieren lassen, dieser stirbt; Fähigkeit verbraucht – korrekt | [Recluse](https://wiki.bloodontheclocktower.com/Recluse), [Slayer](https://wiki.bloodontheclocktower.com/Slayer) |
| Scarlet Woman ≥5 Lebende unmittelbar vor Dämon-Tod | korrekt | [Scarlet Woman](https://wiki.bloodontheclocktower.com/Scarlet_Woman) |
| Virgin: erste Nominierung verbraucht, Recluse (Outsider) löst nichts aus | korrekt | [Virgin](https://wiki.bloodontheclocktower.com/Virgin) |
| Undertaker nur nach Hinrichtung, Slayer-Tod zählt nicht; Ravenkeeper nur bei Nachttod | korrekt | Wiki Undertaker/Ravenkeeper |
| Recluse irrelevant für Washerwoman | korrekt | regeldetails.md |

### tb-08-baron-und-gefolge – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Baron +2 OS: 3 TF (chef, undertaker, FT) / 3 OS (butler, recluse, drunk) / 1 M / 1 D – korrekt | [Baron](https://wiki.bloodontheclocktower.com/Baron) |
| drunk_as | empath – Townsfolk, nicht im Spiel, kein Bluff | validate |
| Bluffs | librarian, monk, soldier – nicht im Spiel, nicht Empath | – |
| Nacht 1 | Chef → Drunk(Empath) → FT → Butler – korrekt | – |
| Recluse für Chef/FT/Undertaker | korrekt | [Recluse](https://wiki.bloodontheclocktower.com/Recluse) |
| Undertaker sieht hingerichteten Drunk als Drunk | korrekt | [Drunk](https://wiki.bloodontheclocktower.com/Drunk) |
| Imp-Selbstmord → Baron wird Imp | korrekt | [Imp](https://wiki.bloodontheclocktower.com/Imp) |


# Ergänzung 2026-12-15: Runde 2

## Balance-Kritik (Ergänzung, Runde 2)

### tb-08-baron-und-gefolge – Titel „Zählappell“
- Der Titel trifft den Kern (Baron verschiebt die Outsider-Zahl, Gut muss Claims zählen) und unterscheidet sich klar von „Des Barons Gefolge“ (11) und „Gift und Gefolge“ (13). Die ID enthält weiterhin „gefolge“, nur kosmetisch.
- **Urteil: OK**


## Regelprüfung (Ergänzung, Runde 2)

Befehl: `cd tools && python -m botc validate ../setups/trouble-brewing/08-spieler.yaml -v` → 0 Fehler, 0 Warnungen.

### tb-08-baron-und-gefolge – Zählappell

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Änderung | nur `title` („Der Baron und sein Gefolge“ → „Zählappell“) | `git show 5bce5f0 -- setups/` |
| Verteilung | 8 Spieler 5/1/1/1, Baron +2 OS → 3 TF / 3 OS / 1 M / 1 D, 0 Traveller – unverändert korrekt | [Baron](https://wiki.bloodontheclocktower.com/Baron) |
| Übrige Inhalte | unverändert gegenüber Runde 1 (BESTANDEN) | reviews/trouble-brewing/08-spieler.md |

**Urteil: BESTANDEN.**
