# Prüfbericht Trouble Brewing – 11 Spieler

## Regelprüfung

Prüfer: regel-pruefer · Validator: `0 Fehler`, nur Hint `tb-drunk-poisoner` (V1, V2) · Basis 11 Spieler: 7 TF / 1 O / 2 M / 1 D (data/rules/player-counts.yaml, [Setup](https://wiki.bloodontheclocktower.com/Setup)).

### tb-11-einsteiger – BESTANDEN MIT ANMERKUNGEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7/1/2/1 = 11, kein Modifikator, 0 Traveller | Setup |
| Drunk-Scheinrolle | Monk, nicht im Spiel, nicht als Bluff | [Drunk](https://wiki.bloodontheclocktower.com/Drunk) |
| Bluffs | Chef, Undertaker, Librarian (+Mayor) – gut, nicht im Spiel | – |
| Nacht 1 | Poisoner → Washerwoman → Investigator → Empath → Fortune Teller; Monk(Drunk) erst ab Nacht 2 | regeldetails.md |
| Starpass / Scarlet Woman | korrekt (≥5 unmittelbar vorher) | [Scarlet Woman](https://wiki.bloodontheclocktower.com/Scarlet_Woman) |
| tips | „Den Drunk-Monk gelegentlich „erfolgreich“ wirken lassen ist nicht nötig“ – suggeriert, der Storyteller könne den Schutz wirken lassen. Die Drunk-Fähigkeit wirkt nie. | [Drunk](https://wiki.bloodontheclocktower.com/Drunk) |

Korrektur (empfohlen): „Der Drunk-Monk schützt nie – Nächte, in denen sein Ziel stirbt, sind die Lernmomente.“

### tb-11-buergermeisterwahl – BESTANDEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7/1/2/1 = 11 | Setup |
| Drunk-Scheinrolle | Fortune Teller, nicht im Spiel, nicht als Bluff | Drunk |
| Bluffs | Ravenkeeper, Soldier, Undertaker (+Librarian) – ok | – |
| Nacht 1 | Drunk als Fortune Teller nach Empath – korrekte Position | regeldetails.md |
| Mayor, Slayer (Fähigkeit verbraucht), Starpass | korrekt | [Mayor](https://wiki.bloodontheclocktower.com/Mayor), [Slayer](https://wiki.bloodontheclocktower.com/Slayer) |

### tb-11-barons-gefolge – DURCHGEFALLEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Baron +2 O statt TF → 5/3/2/1 = 11 ✓; Zählangaben „fünf echte Townsfolk“, „drei Outsider“ stimmen | [Baron](https://wiki.bloodontheclocktower.com/Baron) |
| Drunk-Scheinrolle | Slayer, nicht im Spiel, nicht als Bluff | Drunk |
| Bluffs | Washerwoman, Ravenkeeper, Saint (Outsider-Bluff begründet) | – |
| Nacht 1 | Investigator → Empath → Fortune Teller → Butler → Spy ✓ | regeldetails.md |
| Butler, Spy-Registrierung (watch_out) | korrekt | [Spy](https://wiki.bloodontheclocktower.com/Spy) |
| rationale | **Fehler:** „Empath und Fortune Teller müssen Recluse- und Spy-Registrierungen durchschauen.“ Der Spy registriert nur als gut/Townsfolk/Outsider, nie als Dämon – auf den Fortune Teller hat er keinen Einfluss. Falsches Ja kommt nur von Recluse oder Red Herring. | [Spy](https://wiki.bloodontheclocktower.com/Spy), [Fortune Teller](https://wiki.bloodontheclocktower.com/Fortune_Teller) |

Korrektur: „Der Empath muss Recluse- und Spy-Registrierungen durchschauen, der Fortune Teller den Recluse und seinen Red Herring.“

### Vorschlag für regeldetails.md
- **Spy und Fortune Teller:** Der Spy registriert nur als gut, Townsfolk oder Outsider – nie als Dämon. Für den Fortune Teller ist er bedeutungslos; ein falsches Ja kommt nur vom Recluse oder Red Herring. [Spy](https://wiki.bloodontheclocktower.com/Spy), [Fortune Teller](https://wiki.bloodontheclocktower.com/Fortune_Teller)
- **Drunk:** Die Fähigkeit wirkt nie – der Storyteller kann einen Drunk-Monk nicht „erfolgreich“ schützen lassen. [Drunk](https://wiki.bloodontheclocktower.com/Drunk)

## Balance-Kritik

Werkzeug: `python -m botc score` (Kalibrierung 11 Spieler: Mittel +1,33, SD 3,40). Tauschvorschläge an Kopien in `/tmp` durchgerechnet.

### tb-11-einsteiger (z +0,49, P16) – OK MIT ANMERKUNGEN
- **Böse optimal:** Imp blufft Chef/Librarian (Nacht-1-Infos ohne Gegenprobe), Poisoner sitzt jede Nacht auf Empath oder Fortune Teller. Gegen den Soldier ist der Imp machtlos – er tötet also gezielt die laufenden Infos.
- **Gut optimal:** Bis Tag 2 Washerwoman, Investigator (zeigt Poisoner oder Scarlet Woman), zwei Empath- und zwei FT-Ergebnisse, dazu der Virgin-Test. Das reicht in der Regel, um den Dämon auf drei, vier Spieler einzugrenzen. Kein Weg führt zwangsläufig zum Sieg einer Seite.
- Der Drunk-Monk ist eine „stumme“ Fehlinformation: Er bekommt nie eine falsche Info, sein Fehlen fällt höchstens auf, wenn sein Schützling stirbt. Den „Lernmoment“ (Tipp) gibt es nur, wenn der Imp zufällig genau dieses Ziel wählt – selten. Als Einstieg in Fehlinformation taugt ein Drunk mit Info-Scheinrolle besser.
- Gleiches böses Team wie `tb-11-buergermeisterwahl` (Poisoner + Scarlet Woman + Drunk) – die beiden Varianten unterscheiden sich nur über die Townsfolk.

### tb-11-buergermeisterwahl (z +0,05, P52) – OK MIT ANMERKUNGEN
- **Böse optimal:** Imp blufft Ravenkeeper oder Soldier, lässt den Mayor in Ruhe (Ersatztod ist Storyteller-Wahl, bringt Böse wenig) und tötet Empath/Monk. Der Poisoner hält sich für den Tag bereit, an dem der Slayer claimt. Der Drunk-FT liefert Gut ein falsches „Ja“, das Böse auf einen Guten lenken kann.
- **Gut optimal:** Vier Nacht-1-Infos (Washerwoman, Investigator, Chef, Empath) plus „FT“; der Slayer schießt auf den bestbelegten Kandidaten, Monk schützt den Mayor. Spätestens im Mayor-Finale hat Gut eine echte Chance.
- Ausgeglichen, Schwierigkeit passt. Kritik nur an der Abwechslung zur Einsteiger-Variante (siehe oben).
- **Optionaler Tausch:** Poisoner → Spy ergibt z **+0,64**, P52 (im Profil). Damit hätte 11 drei verschiedene Minion-Paare (P+SW, Spy+SW, Baron+Spy) und die Variante ein eigenes Gefühl (keine Vergiftung, Böse weiß alles). Nachtreihenfolge und Bluff-Hinweise wären anzupassen.

### tb-11-barons-gefolge (z −0,39, P87) – OK MIT ANMERKUNGEN
- **Böse optimal:** Spy liest das Grimoire, Imp tötet Nacht 2/3 Empath und Fortune Teller; Imp blufft Saint (bei drei Outsidern glaubwürdig und hinrichtungssicher). Stärkste Waffe ist der Drunk-Slayer: Schießt er auf den echten Imp, „entlastet“ der Fehlschuss den Dämon öffentlich.
- **Gut optimal:** Investigator zeigt Baron oder Spy, Empath/FT laufen ohne Poisoner – ihre Fehler kommen nur aus Recluse- und Spy-Registrierung, das ist durchschaubar. Ohne Scarlet Woman entscheidet die erste korrekte Dämon-Hinrichtung das Spiel.
- Nur fünf echte Townsfolk, davon zwei passive (Soldier, Mayor) – das Spielgefühl ist gut getroffen „experte“, aber sehr schwankungsanfällig.
- **Abwechslung:** Fast identisch mit `tb-14-drei-gesichter` (Distanz 0,21 – Zufallsbeutel liegen im Mittel bei ≈0,6): gleiche Outsider, Baron+Spy, Investigator/Empath/FT/Soldier/Mayor. Behebung schlage ich bei 14 vor; diese Variante kann bleiben.

### Feedback zur Heuristik
- Drunk-Störwert `1 + Wert/2` behandelt Drunk-Monk (stumm, keine Falschinfo) gleich wie einen Drunk mit Info-Rolle. Vorschlag: nur den `info`-Anteil der Scheinrolle als Fehlinformation werten; Schutz/Nutzen fällt ohnehin weg.
- Drunk-Slayer wird nur über `utility` bewertet; der falsche Freispruch des Dämons ist aber ein echter Böse-Vorteil – mit obigem Vorschlag ggf. eigener Lint.

## Regelprüfung (Runde 2)

Prüfer: regel-pruefer · Basis: `git show HEAD -- setups/` (5cb0c00) · Validator `python3 -m botc validate ../setups/trouble-brewing -v`: 0 Fehler, 0 Warnungen, nur Hints. Geprüft wurden nur die Befunde aus Runde 1 und geänderte Aussagen.

| Variante | Befund Runde 1 | Ergebnis Runde 2 | Beleg | Urteil |
|---|---|---|---|---|
| tb-11-einsteiger | Tip suggerierte „erfolgreichen“ Drunk-Monk | behoben: „Der Drunk-Monk schützt nie – …“ | [Drunk](https://wiki.bloodontheclocktower.com/Drunk) | BESTANDEN |
| tb-11-buergermeisterwahl | – (nur Metriken geändert) | – | – | BESTANDEN |
| tb-11-barons-gefolge | Spy beeinflusse Fortune Teller | behoben: Empath ↔ Recluse/Spy, Fortune Teller ↔ Recluse/Red Herring; Verteilung 5/3/2/1 = 11 unverändert | [Spy](https://wiki.bloodontheclocktower.com/Spy), [Fortune Teller](https://wiki.bloodontheclocktower.com/Fortune_Teller) | BESTANDEN |


---

# Ergänzung 2026-12-15: drei weitere Varianten (Runde 1)

## Balance-Kritik (Ergänzung: neue Varianten)

Kennzahlen: `cd tools && python -m botc score ../setups/trouble-brewing/11-spieler.yaml`

### tb-11-nachtschicht (einsteiger) – z = +0,83, P40
- **Gut optimal:** Librarian (bestätigt den Butler), Chef und Empath liefern Nacht-1-Info, ab Nacht 2 kommen Monk und Undertaker dazu. Gut hat bis Tag 2 gute Kandidaten. Ein Poisoner allein kann das nicht dauerhaft verschleiern.
- **Böse optimal:** Poisoner auf den Empath, der Imp blufft Fortune Teller und meldet täglich „Nein“. Die Scarlet Woman fängt die erste Imp-Hinrichtung ab. Gut-lastig, für eine Lernrunde angemessen.
- Gegenüber tb-11-einsteiger eigenständig (Jaccard 0,25). **Aber über die Spielerzahlen kaum neu:** Mit tb-10-einsteiger teilt sie Librarian, Chef, Empath, Undertaker, Monk, Poisoner und Scarlet Woman (Jaccard 0,58), mit tb-12-ohne-gift Butler, Chef, Mayor, Monk, Ravenkeeper, Scarlet Woman und Undertaker (0,50). Es entsteht eine Einsteiger-Schablone „Starter-Info + Empath + Undertaker + Monk + Ravenkeeper + Mayor + Butler + Scarlet Woman“.
- Ein Probetausch Butler gegen Recluse (TPI-Startbeutel) treibt die Komplexität auf P76. Das ist für Einsteiger zu hoch, also kein Ausweg. Der Butler ist hier vertretbar.
- Empfehlung (optional): Mayor gegen Soldier tauschen. Das senkt die Storyteller-Last und entschärft die Mayor-Häufung (Block-Bericht).
- **Urteil: OK MIT ANMERKUNGEN**

### tb-11-falsche-faehrten (fortgeschritten) – z = +0,54, P76
- **Fast ein Duplikat eines Experten-Beutels der Nachbarzahl:** Mit tb-12-schattenspiel (experte) teilt sie Librarian, Investigator, Undertaker, Virgin, Slayer, Recluse, Poisoner und Spy, also 8 von 10 bzw. 11 Nicht-Dämon-Rollen (Jaccard 0,62, höchster Wert im Block). Mit tb-10-showdown (fortgeschritten) teilt sie Chef, Fortune Teller, Undertaker, Virgin, Slayer, Poisoner und Spy (0,58). Wer 10, 11 und 12 nacheinander spielt, bekommt dreimal „Poisoner + Spy + Slayer + Virgin + Undertaker“.
- **Schwierigkeitsgrad:** Poisoner + Spy + Recluse ist genau die Fehlinfo-Formel, die bei 12 als experte läuft. P76 liegt knapp unter der Obergrenze für fortgeschritten (80). Ich halte die Variante im Spielgefühl für experte.
- **Böse optimal:** Der Spy kennt Slayer und Virgin. Ab Nacht 2 vergiftet der Poisoner den Slayer, der Spy versteckt sich vor Investigator und Chef. Der Imp blufft Empath und belastet gezielt Nachbarn. Gut muss jede Info gegen drei Fehlerquellen prüfen.
- **Korrektur:** Poisoner gegen Scarlet Woman und Slayer gegen Soldier tauschen. Probeweise bewertet: z = +0,69, P40, im Profil fortgeschritten. Das Thema „Registrierungen“ (Spy erscheint gut, Recluse böse) bleibt vollständig erhalten, aktives Gift entfällt, und der Beutel verlässt den Poisoner-Spy-Slayer-Cluster. Folgen: Begründung umschreiben (kein Gift, keine Slayer-Recluse-Falle; neue Falle: Scarlet Woman fängt den Imp-Tod auf), watch_out zu Slayer und Gift streichen, bluffs.alternatives „soldier“ durch „slayer“ ersetzen. Der Hinweis tb-spy-soldier erscheint, ist aber nur ein Hinweis.
- **Urteil: ÜBERARBEITEN**

### tb-11-heiliger-unter-verdacht (experte) – z = −0,95, P76
- **Böse optimal:** Imp oder Poisoner bluffen Investigator bzw. Chef und lenken den Verdacht auf einen Outsider. Ziel ist die Hinrichtung des Saint. Der Poisoner darf dabei den Saint nicht vergiften, sondern Empath oder Fortune Teller. Ohne Spy kennt Böse den Saint aber nicht, der Druck bleibt ein Ratespiel.
- **Gut optimal:** Die Washerwoman bestätigt einen Townsfolk. Der Librarian zeigt mit hoher Wahrscheinlichkeit auf einen der drei Outsider und kann den Saint direkt benennen. Damit bricht die Hauptfalle früh. Empath, Fortune Teller und Undertaker laufen weiter. Ich sehe die Variante näher an ausgeglichen als z = −0,95.
- **Wiederholung:** Mit tb-12-armenhaus (Jaccard 0,50) teilt sie Baron, Butler, Saint, Recluse, Librarian, Empath und Fortune Teller. Mit tb-11-barons-gefolge (gleiche Stufe, 0,33) teilt sie Baron, Butler, Recluse, Empath und Fortune Teller. Die Ideen unterscheiden sich (Saint-Falle gegen Spy/Drunk-Slayer), die Rollenauswahl kaum.
- **Formulierung im Bluff-Hinweis falsch:** „Ein Drunk-Bluff ist nicht möglich (nur gute Rollen)“. Der Drunk ist eine gute Rolle. Der richtige Grund ist, dass einen Drunk zu behaupten sinnlos ist, weil der echte Drunk seine Rolle nicht kennt. Bitte korrigieren.
- Ein Probetausch Butler gegen Drunk (drunk_as Investigator) ergibt z = −1,54 und liegt außerhalb des Experten-Profils. Deshalb ist das kein Vorschlag. Die Rollen-Nähe zu tb-11-barons-gefolge und tb-12-armenhaus bleibt als Anmerkung bestehen.
- **Urteil: OK MIT ANMERKUNGEN**

### Feedback zur Heuristik
- Der Librarian ist in Baron-Beuteln mit Saint ein deutlich stärkerer Konter als `info: 2` abbildet, weil er die Hauptfalle direkt entschärfen kann. Ein Hinweis-Lint „librarian + saint + baron“ mit positivem Shift wäre zu prüfen.


## Regelprüfung (Ergänzung: neue Varianten)

Geprüft: `tb-11-nachtschicht`, `tb-11-falsche-faehrten`, `tb-11-heiliger-unter-verdacht`.
Befehl: `cd tools && python -m botc validate ../setups/trouble-brewing/11-spieler.yaml -v` → 0 Fehler, 0 Warnungen; keine Hinweise zu den neuen Varianten.
Basisverteilung 11 Spieler: 7 TF / 1 OS / 2 M / 1 D. Traveller: 0.

### tb-11-nachtschicht – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7 TF / 1 OS (butler) / 2 M / 1 D – korrekt | – |
| Bluffs | washerwoman, investigator, fortuneteller – nicht im Spiel | – |
| Nacht 1 | Poisoner → Librarian → Chef → Empath → Butler – korrekt | – |
| Librarian zeigt immer Butler außer vergiftet | korrekt (kein Spy, kein Drunk) | – |
| Monk ab N2, nicht selbst; Undertaker nur nach Hinrichtung; Ravenkeeper nur Nachttod | korrekt | regeldetails.md |
| Mayor, Imp-Selbstmord mit SW | korrekt | [Mayor](https://wiki.bloodontheclocktower.com/Mayor), [Scarlet Woman](https://wiki.bloodontheclocktower.com/Scarlet_Woman) |
| „Im Gegensatz zu Bestätigte Stimmen kein Drunk“ | stimmt | 11-spieler.yaml |

### tb-11-falsche-faehrten – ÜBERARBEITEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7 TF / 1 OS (recluse) / 2 M / 1 D – korrekt | – |
| Bluffs | empath, monk, ravenkeeper – nicht im Spiel | – |
| Nacht 1 | Poisoner → Librarian → Investigator → Chef → FT → Spy – korrekt | – |
| watch_out Spy/FT, Spy/Virgin, Slayer/Recluse, vergifteter Slayer | korrekt | [Spy](https://wiki.bloodontheclocktower.com/Spy), [Virgin](https://wiki.bloodontheclocktower.com/Virgin), [Slayer](https://wiki.bloodontheclocktower.com/Slayer) |
| rationale: „Investigator, Chef, **Fortune Teller**, Librarian und Undertaker müssen jede Info gegen **beide** Möglichkeiten prüfen“ | **ungenau**: Der Spy beeinflusst den Fortune Teller nie (registriert nie als Dämon) – genau die in regeldetails.md notierte Fehlerklasse; watch_out sagt es richtig, rationale widerspricht | [Spy](https://wiki.bloodontheclocktower.com/Spy), regeldetails.md |
| „Kein Drunk, kein Mayor, keine SW: anders als Die Bürgermeisterwahl“ | stimmt | – |

Korrektur: Satz in `rationale` präzisieren, z. B. „Investigator, Chef, Librarian und Undertaker müssen jede Info gegen beide Möglichkeiten prüfen, der Fortune Teller nur gegen den Recluse.“

### tb-11-heiliger-unter-verdacht – BESTANDEN (mit Anmerkung)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Baron +2 OS: 5 TF / 3 OS (saint, recluse, butler) / 2 M / 1 D – korrekt | [Baron](https://wiki.bloodontheclocktower.com/Baron) |
| Bluffs | investigator, chef, soldier – ok; Outsider-Bluff begründet abgelehnt | – |
| Nacht 1 | Poisoner → WW → Librarian → Empath → FT → Butler – korrekt | – |
| Saint vergiftet → nichts | korrekt | [Saint](https://wiki.bloodontheclocktower.com/Saint) |
| Recluse für Empath/FT/Undertaker, nicht für WW | korrekt | [Recluse](https://wiki.bloodontheclocktower.com/Recluse) |
| „anders als Des Barons Gefolge: kein Spy, kein Drunk“ | stimmt | – |

Anmerkung: Tipp „vorher klar ansagen, dass jede Hinrichtung endgültig ist“ hat keinen Regelgehalt (Hinrichtungen sind immer endgültig) – streichen oder durch „Saint-Regel vor Spielbeginn erklären“ ersetzen (optional).


# Ergänzung 2026-12-15: Runde 2

## Balance-Kritik (Ergänzung, Runde 2)

Befehl: `cd tools && python -m botc score ../setups/trouble-brewing/11-spieler.yaml` → tb-11-falsche-faehrten z = +0,69, P40.

### tb-11-falsche-faehrten (fortgeschritten) – z = +0,69, P40
- **Korrektur umgesetzt:** Scarlet Woman statt Poisoner, Soldier statt Slayer. Begründung (Fortune Teller nur gegen Recluse und Red Herring, wie vom Regelprüfer gefordert), Nacht 1, watch_out (Scarlet Woman ab 5 Lebenden, Imp-Selbstmord) und Bluffs sind konsistent. Es gibt keine Gift- oder Slayer-Reste außer dem gewollten Slayer-Bluff.
- **Böse optimal:** Der Spy liest Soldier, Virgin und Librarian. Der Imp meidet den Soldier und tötet in Nacht 2 den Fortune Teller oder Undertaker. Der Spy registriert gegenüber Investigator und Chef als gut, der Recluse zieht den Verdacht auf sich. Wird der Imp früh hingerichtet, übernimmt die Scarlet Woman. **Gut optimal:** Librarian, Investigator, Chef und Fortune Teller geben in Nacht 1 viel echte Info. Ohne Gift ist jede Abweichung durch Spy oder Recluse erklärbar und damit rechnerisch auflösbar. Ich sehe Gut leicht vorn, wie die Heuristik. Für fortgeschritten passt das.
- **Schwachstelle:** Gegen einen Spy ist der Soldier fast wirkungslos (Hinweis tb-spy-soldier), weil der Imp ihn einfach meidet. Gut hat damit faktisch sechs aktive Townsfolk. Der Soldier ist nur dann etwas wert, wenn er sich spät outet und als halbwegs vertrauenswürdig gilt. Die Begründung sagt das ehrlich. Ich habe den Tausch in Runde 1 selbst vorgeschlagen und halte ihn trotzdem für vertretbar, weil er den Beutel ins Profil bringt und den Cluster aufbricht.
- **Cluster aufgelöst:** Jaccard zu tb-12-schattenspiel sinkt von 0,62 auf 0,40, zu tb-10-showdown deutlich. Neu höchster Wert: 0,50 zu tb-12-einsteiger (andere Stufe, gemeinsamer Kern Librarian/Investigator/Fortune Teller/Undertaker/Virgin/Recluse/Scarlet Woman). Dazu 0,46 zu tb-10-minion-jagd und tb-10-baron-und-spion. Alles im üblichen Rahmen des Blocks, kein Klon.
- **Urteil: OK MIT ANMERKUNGEN**


## Regelprüfung (Ergänzung, Runde 2)

Befehl: `cd tools && python -m botc validate ../setups/trouble-brewing/11-spieler.yaml -v` → 0 Fehler, 0 Warnungen (Hinweis tb-spy-soldier bei falsche-faehrten).

### tb-11-falsche-faehrten (Poisoner → Scarlet Woman, Slayer → Soldier)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 11 Spieler: 7 TF / 1 OS (recluse) / 2 M (scarletwoman, spy) / 1 D, 0 Traveller – korrekt | data/rules/player-counts.yaml |
| Bluffs | empath, monk, ravenkeeper; Alt. slayer, washerwoman – nicht im Spiel | – |
| Slayer-Bluff „wirkungsloser Schuss sieht aus wie Fehlschuss“ | korrekt (Fehlschuss = nichts passiert) | [Slayer](https://wiki.bloodontheclocktower.com/Slayer) |
| Nacht 1 | Minion-Info → Dämon-Info → Librarian → Investigator → Chef → FT → Spy – korrekt; Poisoner-Zeile entfernt | regeldetails.md |
| rationale: Inv/Chef/Undertaker gegen Spy+Recluse, Librarian gegen Spy, FT nur Recluse/Red Herring | korrekt – Runde-1-Befund behoben | [Spy](https://wiki.bloodontheclocktower.com/Spy), [Recluse](https://wiki.bloodontheclocktower.com/Recluse) |
| „Alle Fähigkeiten von Gut wirken“ | korrekt (kein Poisoner, kein Drunk) | – |
| Soldier ohne Gift immer sicher vor Imp; Hinrichtung tötet; Angriff → niemand stirbt (kein Mayor) | korrekt | [Soldier](https://wiki.bloodontheclocktower.com/Soldier) |
| Scarlet Woman ≥5 unmittelbar vorher, Traveller zählen nicht | korrekt | [Scarlet Woman](https://wiki.bloodontheclocktower.com/Scarlet_Woman) („Travellers do not count as players …“) |
| Imp-Selbstmord: lebender Minion, bei ≥5 zuerst SW | korrekt | [Imp](https://wiki.bloodontheclocktower.com/Imp), regeldetails.md |
| Tipp „nichts ankündigen, nur verkünden, dass das Spiel weitergeht, ohne Grund“ | regelkonform („continues as if nothing happened“) | [Scarlet Woman](https://wiki.bloodontheclocktower.com/Scarlet_Woman) |
| Virgin/Spy, Virgin/Recluse, Undertaker | korrekt | [Virgin](https://wiki.bloodontheclocktower.com/Virgin) |
| „Kein Drunk, kein Mayor, kein Poisoner: anders als Die Bürgermeisterwahl“ | stimmt (dort Drunk, Mayor, Poisoner) | 11-spieler.yaml |

Optionale Anmerkung: Im SW-Tipp könnte ergänzt werden, dass die neue Imp in derselben Nacht geweckt wird (YOU ARE + Imp-Token) – [Scarlet Woman](https://wiki.bloodontheclocktower.com/Scarlet_Woman), How to Run.

**Urteil: BESTANDEN.**

### tb-11-heiliger-unter-verdacht (Bluff-Hinweis)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Neuer Satz „Drunk-Claim sinnlos, weil der echte Drunk seine Rolle nicht kennt“ | korrekt; Drunk zudem nicht im Spiel und nie als Bluff zulässig | [Drunk](https://wiki.bloodontheclocktower.com/Drunk), regeldetails.md |
| Verteilung | Baron +2 OS: 5/3/2/1 – unverändert korrekt | [Baron](https://wiki.bloodontheclocktower.com/Baron) |
| Runde-1-Anmerkung „jede Hinrichtung endgültig“ | nicht umgesetzt (optional, kein Regelfehler) | – |

**Urteil: BESTANDEN.**
