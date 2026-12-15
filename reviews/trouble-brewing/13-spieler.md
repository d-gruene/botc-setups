# Prüfbericht Trouble Brewing – 13 Spieler

## Regelprüfung

Prüfer: regel-pruefer · Validator: `0 Fehler`, Hints `tb-spy-ravenkeeper` (V1), `tb-drunk-poisoner` (V3) · Basis 13 Spieler: 9 TF / 0 O / 3 M / 1 D.

### tb-13-einsteiger – BESTANDEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 9/0/3/1 = 13; „Neun Townsfolk“, „Drei Minions“ stimmen | [Setup](https://wiki.bloodontheclocktower.com/Setup) |
| Bluffs | Monk, Fortune Teller, Mayor – nicht im Spiel | – |
| Librarian bei 0 Outsidern, Spy als Outsider | korrekt | [Spy](https://wiki.bloodontheclocktower.com/Spy) |
| Nacht 1 | Poisoner → Washerwoman → Librarian → Investigator → Chef → Empath → Spy ✓ | regeldetails.md |
| Virgin + Spy, Starpass | korrekt | [Scarlet Woman](https://wiki.bloodontheclocktower.com/Scarlet_Woman) |

### tb-13-barons-ball – BESTANDEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Baron: 9→7 TF, 0→2 O → 7/2/3/1 = 13 ✓ | [Baron](https://wiki.bloodontheclocktower.com/Baron) |
| Bluffs | Washerwoman, Undertaker, Saint (+Ravenkeeper) | – |
| Nacht 1 | Chef → Empath → Fortune Teller → Butler → Spy ✓ | regeldetails.md |
| Recluse für Empath/FT/Chef/Slayer; Slayer-Schuss auf Recluse kann töten | korrekt | [Recluse](https://wiki.bloodontheclocktower.com/Recluse), [Slayer](https://wiki.bloodontheclocktower.com/Slayer) |
| Mayor, Butler, Starpass | korrekt | – |

### tb-13-gift-und-gefolge – BESTANDEN MIT ANMERKUNGEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Baron → 7/2/3/1 = 13 ✓ | Baron |
| Drunk-Scheinrolle | Chef, nicht im Spiel, nicht als Bluff | [Drunk](https://wiki.bloodontheclocktower.com/Drunk) |
| Nacht 1 | Poisoner → Washerwoman → Drunk(Chef) → Empath → Fortune Teller ✓ | regeldetails.md |
| bluffs.notes | „…der Imp einen davon (oder den Recluse) benennen kann“ – der Recluse ist selbst einer der Outsider; außerdem kennt der Imp die Outsider nicht, er kann nur raten. | Recluse |

Korrektur (empfohlen): „Librarian passt, weil mit dem Baron Outsider zu erwarten sind; der Imp muss aber raten, wer sie sind.“

## Balance-Kritik

Werkzeug: `python -m botc score` (Kalibrierung 13 Spieler: Mittel +4,40, SD 3,26 – hoch, weil 0 Basis-Outsider). Tauschvorschläge an Kopien in `/tmp` durchgerechnet.

### tb-13-einsteiger (z +0,34, P31) – OK MIT ANMERKUNGEN
- **Böse optimal:** Spy macht dem Imp einen Fortune-Teller-Bluff stimmig (gefährlich für Gut), Poisoner sitzt auf dem Empath, Imp meidet den Ravenkeeper (Spy kennt ihn). Scarlet Woman fängt den ersten Imp-Tod auf.
- **Gut optimal:** Sechs Nacht-1-Infos (Washerwoman, Librarian, Investigator, Chef, Empath + Spy-Registrierung als Störung). Bei vier Bösen unter 13 sind Chef und Empath sehr aussagekräftig; Virgin und Soldier sichern ab.
- Der Librarian ist bei 0 Outsidern fast wirkungslos (lernt „0“, bestätigt höchstens, dass niemand Drunk ist). Für Einsteiger ist eine nächtlich aktive Rolle wertvoller.
- Spy ist für einen Einsteiger-Minion schwer zu spielen – bei 13 Spielern ohne Baron aber unvermeidbar (einzige baronfreie Minion-Kombination ist Poisoner+Spy+SW). Im Storyteller-Text darauf hinweisen.
- **Tausch:** Librarian → Monk ergibt z **+0,34** (unverändert), P31. Monk ist derzeit Bluff → Librarian als Bluff übernehmen (bei 0 Outsidern ein bequemer Bluff für den Imp, aber das ist Lernstoff).

### tb-13-barons-ball (z −0,43, P72) – OK MIT ANMERKUNGEN
- **Böse optimal:** Spy liest, Imp tötet Empath/FT (Monk schützt evtl.), Imp blufft Saint oder Undertaker mit Spy-Hilfe. Recluse-Registrierung auf FT/Empath/Chef.
- **Gut optimal:** Ohne Poisoner und ohne Drunk sind Chef, Empath und Fortune Teller verlässlich bis auf Spy/Recluse. Dazu Slayer, Soldier, Mayor. Ich halte die Variante eher für **gut-lastig** als für leicht böse – TPI: Spy+Butler ist für Gut leichter als Drunk+Poisoner.
- Gutes „fortgeschritten“-Gefühl. Problem ist die Wiederholung mit 14 (gleiche Minions Baron+Spy+SW, Butler+Recluse, fünf gleiche Townsfolk; Distanz 0,31) – Behebung bei 14 vorgeschlagen.

### tb-13-gift-und-gefolge (z −1,35, P72) – OK
- **Böse optimal:** Poisoner auf Empath/FT, Drunk-Chef liefert eine falsche Zahl, Recluse verfälscht; Imp blufft Librarian und benennt Recluse/Drunk als Outsider. Scarlet Woman als Rückversicherung.
- **Gut optimal:** Empath, Fortune Teller und Undertaker laufen; Monk, Virgin, Mayor. Gut muss Widersprüche zwischen drei laufenden Infos auflösen – fordernd, aber machbar.
- Härteste Variante des Blocks laut Zahl, in meiner Einschätzung aber eher ausgeglichen: Der Baron-Platz hat keine laufende Wirkung, und Gut behält drei laufende Infos. Für „experte“ passend.

### Feedback zur Heuristik
- Bei 13 Spielern (0 Basis-Outsider) kostet ein Baron zwei Townsfolk-Werte – die Zahl fällt dadurch um ≈1,3 z. 13-barons-ball und 13-gift-und-gefolge erscheinen dadurch böser, als ich sie einschätze. Stützt den offenen Punkt aus Praxistest 2 (Baron-Beutel ~2 z zu böse?).
- Die fehlende Poisoner-/Drunk-Störung (13-barons-ball) hat keinen eigenen Lint; ein Hint „kein Poisoner und kein Drunk“ mit Verschiebung +0,5 wäre analog zu `tb-spy-no-misdirect`.

## Regelprüfung (Runde 2)

Prüfer: regel-pruefer · Basis: `git show HEAD -- setups/` (5cb0c00) · Validator `python3 -m botc validate ../setups/trouble-brewing -v`: 0 Fehler, 0 Warnungen, nur Hints.

### tb-13-einsteiger – unverändert (nur Metriken) – BESTANDEN

### tb-13-ratssitzung (neu, ersetzt tb-13-barons-ball) – DURCHGEFALLEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 9 TF / 0 O / 3 M / 1 D = 13, kein Modifikator; „Neun Townsfolk ohne Outsider“ stimmt | [Setup](https://wiki.bloodontheclocktower.com/Setup) |
| Bluffs | Investigator, Chef, Ravenkeeper (+Empath) – gut, nicht im Spiel; Spy-gestützter Empath-Bluff plausibel | [Spy](https://wiki.bloodontheclocktower.com/Spy) |
| Nacht 1 | Poisoner → Washerwoman → Librarian → Fortune Teller → Spy ✓ (Monk, Undertaker nicht in Nacht 1) | regeldetails.md |
| Librarian bei 0 Outsidern | korrekt (0, außer vergiftet oder Spy registriert als Outsider) | [Librarian](https://wiki.bloodontheclocktower.com/Librarian) |
| Slayer, Mayor, Starpass/Scarlet Woman | korrekt | [Slayer](https://wiki.bloodontheclocktower.com/Slayer), [Mayor](https://wiki.bloodontheclocktower.com/Mayor), [Imp](https://wiki.bloodontheclocktower.com/Imp) |
| Zählung „Slayer, Virgin, Soldier, Monk und Mayor“ | alle fünf im Spiel ✓ | – |
| watch_out Virgin | **Fehler:** „Die Virgin reagiert nur auf die erste Nominierung durch einen Townsfolk“ – liest sich, als verbrauche eine Nominierung durch einen Nicht-Townsfolk die Fähigkeit nicht. Laut Wiki verliert die Virgin ihre Fähigkeit nach der **ersten** Nominierung, egal wer nominiert. | [Virgin](https://wiki.bloodontheclocktower.com/Virgin) |

Korrektur: „Die Virgin reagiert nur auf die erste Nominierung und nur, wenn ein Townsfolk sie nominiert; der Spy darf dabei als Townsfolk registrieren.“ (Formulierung wie in TB 14/15.)

Nachtrag: Im Arbeitsbaum liegt (noch nicht committet, nicht von mir) bereits eine Änderung aller Virgin-Hinweise in TB 11–15 auf „Die erste Nominierung verbraucht die Virgin-Fähigkeit; ist der Nominierende ein Townsfolk (der Spy darf so registrieren), wird er sofort hingerichtet.“ Diese Formulierung ist korrekt ([Virgin](https://wiki.bloodontheclocktower.com/Virgin)); mit ihrem Commit ist der Befund behoben und das Urteil BESTANDEN.

### tb-13-gift-und-gefolge – BESTANDEN
| Befund Runde 1 | Ergebnis | Beleg |
|---|---|---|
| bluffs.notes „Imp kann … (oder den Recluse) benennen“ | behoben: „der Imp kennt sie nicht, kann aber eine plausible Paarung raten“ | [Recluse](https://wiki.bloodontheclocktower.com/Recluse) |

### Vorschlag für regeldetails.md
- **Virgin:** Die erste Nominierung verbraucht die Fähigkeit immer – auch wenn der Nominierende kein Townsfolk ist oder die Virgin vergiftet/betrunken ist. Nicht „erste Nominierung durch einen Townsfolk“ schreiben. [Virgin](https://wiki.bloodontheclocktower.com/Virgin)


---

# Ergänzung 2026-12-15: drei weitere Varianten (Runde 1)

## Balance-Kritik (Ergänzung: neue Varianten)

Kennzahlen: `cd tools && python -m botc score ../setups/trouble-brewing/13-spieler.yaml`

### tb-13-totenwache (einsteiger) – z = +0,75, P59 (P-COMPLEXITY quittiert)
- **Zur Quittierung:** Die Begründung ist im Kern tragfähig. Der Sprung von P14 (tb-13-einsteiger) auf P59 entsteht durch einen einzigen Komplexitätspunkt (Mayor 2 statt Soldier 1). Das ist ein Artefakt der sehr schmalen Verteilung bei 13. Ohne Baron sind die drei Minions fest, und die übrigen nicht benutzten Townsfolk (Washerwoman, Librarian, Soldier, Slayer) laufen entweder der Idee zuwider oder machen die Variante zum Klon. Probeweise mit Soldier statt Mayor: z = +0,59, P14, aber Jaccard 0,71 zu tb-13-einsteiger. Der Mayor ist also die bessere Wahl.
- **Schwachstelle der Begründung:** „Die Zusatzlast trägt der Storyteller, nicht die Neulinge“ greift zu kurz. Einsteiger-Beutel werden oft auch von neuen Storytellern geleitet, und die Mayor-Umleitung ist für sie die heikelste Entscheidung. Der vorhandene Tipp („lieber den Angriff wirken lassen“) entschärft das. Ich würde ihn in der Quittierung ausdrücklich nennen.
- **Gut optimal:** Empath und Fortune Teller jede Nacht, Investigator und Chef als Start, Virgin als Bestätigung. Bei vier Bösen unter 13 hat Gut bis Tag 2 genug Material. **Böse optimal:** Der Spy kennt Ravenkeeper und Monk und liefert Bluffs. Der Poisoner hält den Empath unscharf, die Scarlet Woman sichert ab. Gut leicht vorn, wie gewollt.
- Gegenüber tb-13-einsteiger (Jaccard 0,60) im Rollenumfang nah, das liegt bei 13 an der Struktur. Das Spielgefühl unterscheidet sich (laufende Info statt Nacht-1-Dump). Der Spy ist in einer Einsteigerrunde bei 13 ohne Baron unvermeidbar.
- **Urteil: OK MIT ANMERKUNGEN**

### tb-13-spiegelkabinett (fortgeschritten) – z = −0,65, P59
- Die Idee (keine aktive Lüge, die Täuschung kommt aus Spy, Recluse und Drunk) ist klar und gegenüber tb-13-ratssitzung eigenständig (Jaccard 0,33).
- **Böse optimal:** Der Butler-Bluff ist stark. Es gibt zwei Outsider, davon meldet sich nur der Recluse, also passt ein Butler-Claim genau zur Zählung. Der Spy versteckt sich vor Washerwoman, Investigator und Empath, die Scarlet Woman sichert ab. Der Baron selbst tut nichts.
- **Gut optimal:** Sechs echte Inforollen plus Monk, kein Gift. Wer die Registrierungsfreiheit von Spy und Recluse systematisch aus den Infos herausrechnet, findet den Imp. Ich sehe das Spiel ausgeglichen. Die Heuristik ist etwas zu böse.
- **Komplexität P59 unterschätzt:** Registrierungen gegenüber sechs Inforollen plus Drunk-Undertaker sind eine hohe Storyteller-Last (der eigene Tipp verlangt Buchführung pro Nacht). Für fortgeschritten noch tragbar.
- **Wiederholung:** Jaccard 0,64 zu tb-12-armenhaus (gleiche Stufe, Nachbarzahl; gemeinsamer Kern Baron/Scarlet Woman/Drunk/Recluse und fünf Inforollen, beide `drunk_as: undertaker`). Ich empfehle, das bei tb-12-armenhaus über `drunk_as` zu lösen (siehe balance-12). Dann kann diese Variante bleiben, wie sie ist.
- **Urteil: OK MIT ANMERKUNGEN**

### tb-13-ohne-netz (experte) – z = −0,96, P99
- **Böse optimal:** Ab Nacht 2 kennt Böse über den Spy Slayer, Virgin und Mayor. Der Poisoner legt sich auf den Slayer, der Spy versteckt sich vor Investigator und Empath, der Imp blufft Fortune Teller und meidet den Mayor. Ohne Scarlet Woman muss der Imp unauffällig bleiben. Ein Selbstmord in der Nacht ist die einzige Notbremse.
- **Gut optimal:** Slayer-Schuss an Tag 1, bevor der Spy ihn ausliefert. Die Virgin früh testen lassen. Jeder Treffer auf den Imp beendet das Spiel. Gut hat damit mehr direkte Siegwege als in jedem anderen 13er-Beutel, Böse hat dafür die meiste Info-Kontrolle. Diese Spannung ist gut, das Ergebnis aber stark von der Slayer-Recluse-Entscheidung des Storytellers abhängig (der eigene Tipp dazu ist richtig).
- P99 ist die höchste Komplexität im Block, für experte passend.
- **Wiederholung:** Mit tb-12-schattenspiel teilt sie Librarian, Investigator, Undertaker, Virgin, Slayer, Recluse, Poisoner und Spy (Jaccard 0,53). Sie gehört zum Cluster „Poisoner + Spy + Slayer + Virgin + Undertaker“, der in 10, 11, 12 und 13 je mindestens einmal vorkommt. Die fehlende Scarlet Woman und der Baron grenzen sie im Spielgefühl ausreichend ab.
- Baron in drei von sechs 13er-Beuteln. Das ist bei 13 strukturell erzwungen, wenn die Minion-Riege variieren soll (ohne Baron sind die Minions immer Poisoner/Spy/Scarlet Woman). Akzeptiert.
- **Urteil: OK MIT ANMERKUNGEN**

### Feedback zur Heuristik
- Bei 13 Spielern ist die Komplexitätsverteilung so schmal, dass ein Punkt von P14 auf P59 springt. Für die Profilprüfung wäre ein absoluter Toleranzpunkt oder eine geglättete Perzentil-Berechnung fairer als eine harte Grenze von 55.


## Regelprüfung (Ergänzung: neue Varianten)

Geprüft: `tb-13-totenwache`, `tb-13-spiegelkabinett`, `tb-13-ohne-netz`.
Befehl: `cd tools && python -m botc validate ../setups/trouble-brewing/13-spieler.yaml -v` → 0 Fehler, 1 Warnung (P-COMPLEXITY bei totenwache, quittiert). Hint: totenwache tb-spy-ravenkeeper.
Basisverteilung 13 Spieler: 9 TF / 0 OS / 3 M / 1 D. Traveller: 0.

### tb-13-totenwache – ÜBERARBEITEN (Quittierung)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 9/0/3/1 – korrekt | – |
| Bluffs | washerwoman, librarian, soldier – nicht im Spiel | – |
| Nacht 1 | Poisoner → Investigator → Chef → Empath → FT → Spy – korrekt | – |
| FT: falsches Ja nur Red Herring oder Gift | korrekt | regeldetails.md |
| Virgin + Spy | korrekt | [Virgin](https://wiki.bloodontheclocktower.com/Virgin) |
| Imp-Selbstmord mit SW | korrekt | – |
| „Die große Ratsversammlung“ | Rollenangabe stimmt | 13-spieler.yaml |
| Quittierung P-COMPLEXITY: „allein durch den Mayor“ | **stimmt** – nachgerechnet: Mayor durch soldier/washerwoman/librarian ersetzt → Warnung entfällt | Testkopie im Scratchpad, `validate -v` |
| Quittierung: „braucht die Variante Mayor oder Slayer, um sich abzuheben“ | **nicht haltbar**: Mit Soldier statt Mayor unterscheidet sich die Variante weiterhin klar (FT, Monk, Ravenkeeper statt WW, Librarian), und die Warnung verschwindet; nur der Slayer-Vergleich ist begründet | Rollenvergleich 13-spieler.yaml |

Korrektur (eine von beiden):
1. Mayor durch Soldier ersetzen, Soldier aus den Bluffs nehmen (Ersatz z. B. mayor oder slayer als Alternative), Quittierung entfernen; oder
2. Begründung ehrlich umschreiben: Soldier wäre möglich und würde die Warnung beseitigen; Mayor wird bewusst gewählt, weil … (z. B. Endspielziel, Gut-Lastigkeit des Soldier) – ohne die falsche Behauptung, nur Mayor oder Slayer kämen in Frage.

### tb-13-spiegelkabinett – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Baron +2 OS: 7 TF / 2 OS (drunk, recluse) / 3 M / 1 D – korrekt | [Baron](https://wiki.bloodontheclocktower.com/Baron) |
| drunk_as | undertaker – nicht im Spiel, nicht als Bluff | – |
| Bluffs | ravenkeeper, soldier, butler – Butler-Bluff (Outsider) begründet | regeldetails.md |
| Nacht 1 | WW → Librarian → Investigator → Chef → Empath → FT → Spy – korrekt; Drunk-Undertaker nicht in N1 | – |
| „Spy und Recluse können auch tot registrieren“ | **korrekt, verifiziert**: Spy „might register as good & as a Townsfolk or Outsider, even if dead“; Recluse „might register as evil & as a Minion or Demon, even if dead“ | [Spy](https://wiki.bloodontheclocktower.com/Spy), [Recluse](https://wiki.bloodontheclocktower.com/Recluse) |
| FT: Spy nie Dämon | korrekt | – |
| Zählung „sechs echte Infos plus Monk“ | stimmt (WW, Lib, Inv, Chef, Empath, FT) | – |
| „Gift und Gefolge (Baron, Poisoner, SW)“ | stimmt | 13-spieler.yaml |

### tb-13-ohne-netz – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Baron +2 OS: 7 TF / 2 OS (butler, recluse) / 3 M (baron, poisoner, spy) / 1 D – korrekt | – |
| Bluffs | chef, fortuneteller, monk – nicht im Spiel | – |
| Nacht 1 | Poisoner → Librarian → Investigator → Empath → Butler → Spy – korrekt | – |
| Imp-Selbstmord: ST wählt lebenden Minion, weckt neuen Imp | **korrekt, verifiziert**: How to Run (an den ST gerichtet) „choose an alive Minion … Wake the new Imp“ | [Imp](https://wiki.bloodontheclocktower.com/Imp) |
| Ohne SW: Imp-Tod durch Hinrichtung/Slayer beendet das Spiel | korrekt | – |
| Slayer/Recluse, vergifteter Slayer, Virgin+Spy, Undertaker+Spy/Recluse, Butler, Mayor | korrekt | Wiki Slayer/Recluse/Virgin/Butler/Mayor |
| „Anders als Ratssitzung bei Nacht: Outsider, kein Ersatzdämon“ | stimmt (Ratssitzung hat SW, 0 OS) | 13-spieler.yaml |

### Vorschlag für regeldetails.md
- **Drunk/Butler und Virgin:** Ein Drunk, der sich für einen Townsfolk hält, wird beim Nominieren der Virgin **nicht** hingerichtet (er ist Outsider); die Fähigkeit ist dennoch verbraucht. In Setups mit Drunk + Virgin im watch_out erwähnen. [Virgin](https://wiki.bloodontheclocktower.com/Virgin) (Beispiel „The Drunk, who thinks they are the Chef, nominates the Virgin“)
- **Monk in Aufzählungen „jede Nacht“:** Der Monk wacht nicht in Nacht 1 – auch in `rationale` nicht unter „jede Nacht“ führen.


# Ergänzung 2026-12-15: Runde 2

## Balance-Kritik (Ergänzung, Runde 2)

Befehl: `cd tools && python -m botc validate ../setups/trouble-brewing/` → P-COMPLEXITY bei tb-13-totenwache (P59) quittiert, 0 Fehler.

### tb-13-totenwache (einsteiger) – z = +0,75, P59 – Quittierung P-COMPLEXITY
- **Trägt die Begründung jetzt? Ja.** Der vom Regelprüfer beanstandete Satz („braucht Mayor oder Slayer, um sich abzuheben“) ist weg. Die neue Begründung nennt die Ursache (Mayor, Gewicht 2), die Alternative mit ihrem Preis (Soldier: P14, aber Jaccard 0,71 zu tb-13-einsteiger; deckt sich mit meiner Nachrechnung aus Runde 1) und die Entschärfung für neue Storyteller. Die geforderte Faustregel steht jetzt konkret in den tips: Umleitung als Kann-Regel, im Zweifel wirken lassen, vorab entscheiden, umgeleiteten Tod wie einen normalen Nachttod behandeln (Ravenkeeper wacht auf).
- Kleine Anmerkung: „vor dem Spiel grundsätzlich entscheiden … nur in den letzten Nächten“ macht die Umleitung vorhersehbar, wenn der Storyteller das der Gruppe verrät. Das ist für eine Lernrunde unkritisch, nur „nie ansagen“ gilt sinngemäß auch für diese Vorab-Regel.
- **Balance und Abwechslung unverändert:** Gut leicht vorn, wie gewollt. Jaccard 0,60 zu tb-13-einsteiger und 0,53 zu tb-12-ohne-gift bzw. tb-12-einsteiger. Die Runde-2-Korrekturen anderer Varianten haben hier keine neue Nähe erzeugt.
- **Urteil: OK**


## Regelprüfung (Ergänzung, Runde 2)

Befehl: `cd tools && python -m botc validate ../setups/trouble-brewing/13-spieler.yaml -v` → 0 Fehler, 1 Warnung (P-COMPLEXITY bei totenwache, quittiert).

### tb-13-totenwache

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 13 Spieler: 9 TF / 0 OS / 3 M / 1 D, 0 Traveller – korrekt | data/rules/player-counts.yaml |
| Mayor-Umleitung ist Kann-Regel | korrekt („may choose that a different player dies“) | [Mayor](https://wiki.bloodontheclocktower.com/Mayor) |
| Ersatzopfer wie normaler Nachttod; Ravenkeeper wacht dann auf | korrekt (Wiki-Beispiel: Imp greift Mayor an, ST wählt Ravenkeeper; Ravenkeeper wacht bei Nachttod) | [Mayor](https://wiki.bloodontheclocktower.com/Mayor), [Ravenkeeper](https://wiki.bloodontheclocktower.com/Ravenkeeper) |
| „Nie ansagen, dass umgeleitet wurde“ | korrekt (Tod wird ohne Ursache verkündet) | [Mayor](https://wiki.bloodontheclocktower.com/Mayor) |
| Grundsatzentscheidung vor dem Spiel, Umleitung nur in den letzten Nächten | Leitungsratschlag ohne Regelverstoß; deckt sich mit Wiki-Empfehlung, den Mayor bis zum Finaltag zu halten | [Mayor](https://wiki.bloodontheclocktower.com/Mayor) |
| Lücke im Tipp | Monk ist im Spiel: Wählt der ST als Ersatzopfer einen Monk-geschützten (oder toten) Spieler, stirbt **niemand** – im Tipp nicht erwähnt | [Mayor](https://wiki.bloodontheclocktower.com/Mayor) („a player protected by the Monk, that player does not die tonight“) |
| Quittierung P-COMPLEXITY | jetzt ehrlich: P14 mit Soldier **nachgerechnet** (Testkopie, `validate` erwartet balance_z=0.59, complexity_pct=14); Jaccard 0,71 zu tb-13-einsteiger nachgezählt (10 gemeinsame / 14 Rollen); falsche Behauptung „nur Mayor oder Slayer“ entfernt; Verweis auf Tipp vorhanden | Scratchpad-Testkopie, 13-spieler.yaml |

**Urteil: BESTANDEN MIT ANMERKUNGEN.** Im Mayor-Tipp ergänzen: „Ein Monk-geschützter oder bereits toter Spieler als Ersatzopfer bedeutet: niemand stirbt.“ Redaktionell: „ - “ als Gedankenstrich durch „ – “ ersetzen.

### Vorschlag für regeldetails.md
- **Mayor-Ersatzopfer:** Wählt der Storyteller einen toten Spieler, den Soldier oder einen Monk-geschützten Spieler, stirbt in dieser Nacht niemand. In Tipps zur Umleitung erwähnen, wenn Monk oder Soldier im Spiel sind. [Mayor](https://wiki.bloodontheclocktower.com/Mayor)
