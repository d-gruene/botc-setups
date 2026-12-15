# Prüfbericht Trouble Brewing – 12 Spieler

## Regelprüfung

Prüfer: regel-pruefer · Validator: `0 Fehler`, Hints `tb-drunk-poisoner` (alle), `tb-spy-ravenkeeper` (V3) · Basis 12 Spieler: 7 TF / 2 O / 2 M / 1 D.

### tb-12-einsteiger – BESTANDEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7/2/2/1 = 12, 0 Traveller | [Setup](https://wiki.bloodontheclocktower.com/Setup) |
| Drunk-Scheinrolle | Monk, nicht im Spiel, nicht als Bluff | [Drunk](https://wiki.bloodontheclocktower.com/Drunk) |
| Bluffs | Washerwoman, Chef, Butler (Outsider-Bluff begründet) | – |
| Nacht 1 | Poisoner → Librarian → Investigator → Fortune Teller ✓ | regeldetails.md |
| Recluse-Registrierung (Investigator, FT, Undertaker, Ravenkeeper) | korrekt, alle im Spiel | [Recluse](https://wiki.bloodontheclocktower.com/Recluse) |
| Starpass / Scarlet Woman | korrekt | [Scarlet Woman](https://wiki.bloodontheclocktower.com/Scarlet_Woman) |

### tb-12-heilige-trunkenheit – DURCHGEFALLEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7/2/2/1 = 12 | Setup |
| Drunk-Scheinrolle | Slayer, nicht im Spiel, nicht als Bluff | Drunk |
| Bluffs | Monk, Ravenkeeper, Soldier (+Chef) – ok | – |
| Nacht 1 | Poisoner → Washerwoman → Librarian → Investigator → Empath ✓ | regeldetails.md |
| Saint (vergiftet), Mayor, Starpass | korrekt | [Saint](https://wiki.bloodontheclocktower.com/Saint), [Mayor](https://wiki.bloodontheclocktower.com/Mayor) |
| rationale | **Fehler:** „sein Schuss geht ins Leere, verrät aber womöglich, wer nicht der Dämon ist.“ Der Schuss eines Drunk-Slayers scheitert immer – auch auf den Dämon. Er verrät nichts, sondern führt eher in die Irre. | [Drunk](https://wiki.bloodontheclocktower.com/Drunk) |
| tips | **Fehler:** „Gift auf den Saint ist ein starkes Mittel; nur einsetzen, wenn es das Spiel spannend hält.“ Das Giftziel wählt der Poisoner-Spieler, nicht der Storyteller. | [Poisoner](https://wiki.bloodontheclocktower.com/Poisoner) |

Korrekturen: rationale → „sein Schuss scheitert immer – auch auf den Dämon – und kann Gut so auf eine falsche Fährte führen.“ Tip streichen oder ersetzen, z. B. „Ist der Saint vergiftet und wird hingerichtet, verliert Gut nicht – das öffentlich nicht erklären.“

### tb-12-schattenspiel – BESTANDEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7/2/2/1 = 12 | Setup |
| Drunk-Scheinrolle | Fortune Teller, nicht im Spiel, nicht als Bluff | Drunk |
| Bluffs | Washerwoman, Chef, Soldier (+Mayor) | – |
| Nacht 1 | Poisoner → Librarian → Investigator → Drunk(FT) → Spy ✓ | regeldetails.md |
| Virgin + Spy, Slayer verbraucht | korrekt | [Spy](https://wiki.bloodontheclocktower.com/Spy), [Slayer](https://wiki.bloodontheclocktower.com/Slayer) |
| Hint tb-spy-ravenkeeper | in rationale thematisiert (Taktik dort zulässig) | – |

### Vorschlag für regeldetails.md
- **Drunk-Slayer:** Sein Schuss scheitert immer, auch auf den Dämon – er liefert keine Information über das Ziel. [Drunk](https://wiki.bloodontheclocktower.com/Drunk)
- **Poisoner:** Das Giftziel wählt der Poisoner-Spieler. Storyteller-Tipps dürfen nicht so formuliert sein, als steuere der Storyteller das Gift (wiederkehrend: TB 12, TB 14). [Poisoner](https://wiki.bloodontheclocktower.com/Poisoner)

## Balance-Kritik

Werkzeug: `python -m botc score` (Kalibrierung 12 Spieler: Mittel −1,08, SD 3,26). Tauschvorschläge an Kopien in `/tmp` durchgerechnet.

### tb-12-einsteiger (z +0,33, P42) – OK MIT ANMERKUNGEN
- **Böse optimal:** Poisoner auf Fortune Teller, Imp tötet Undertaker; Recluse-Registrierung lenkt FT und Investigator. Imp blufft Washerwoman/Chef oder Butler.
- **Gut optimal:** Librarian zeigt Recluse oder Drunk (zwei Outsider), Investigator einen Minion, FT sucht, Undertaker bestätigt. Virgin und Soldier sind feste Anker.
- Drei Fehlinformationsquellen (Poisoner, Drunk, Recluse) für Einsteiger – mehr als im TPI-Startbeutel (dort Scarlet Woman statt Poisoner). Gleichzeitig fehlt der Empath, die einsteigerfreundlichste laufende Info.
- Drunk-Monk wiederholt `tb-11-einsteiger` (stumme Fehlinformation, siehe 11).
- **Tausch:** Soldier → Empath ergibt z **+0,64**, P42 (im Profil); zusätzlich `drunk_as: chef` statt Monk (z unverändert) macht den Drunk sichtbar und unterscheidet die Variante von 11. Empath ist dann kein Bluff-Kandidat mehr; Soldier wird frei als Bluff. **Achtung:** Nicht mit dem optionalen Tausch bei `tb-12-schattenspiel` kombinieren – zusammen E-SIMILAR (0,29).

### tb-12-heilige-trunkenheit (z +0,02, P42) – OK MIT ANMERKUNGEN
- **Böse optimal:** Imp blufft Monk/Ravenkeeper/Soldier; Böse kennt den Saint nicht (kein Spy) und muss auf einen Saint-Claim warten. Hauptwaffe: Drunk-Slayer schießt auf den Imp und „entlastet“ ihn.
- **Gut optimal:** Washerwoman, Librarian (zeigt Saint oder Drunk – enttarnt den Slayer evtl. als Drunk), Investigator, Empath, Undertaker, Virgin – sehr viel Information. Mayor-Finale realistisch.
- Rationale-Satz „Schuss … verrät aber womöglich, wer nicht der Dämon ist“ ist balance-relevant falsch: Der Schuss des Drunk verrät **nichts**, er erzeugt einen falschen Freispruch. Bitte umformulieren.
- Schwierigkeit passt; Saint macht frühe Fehlhinrichtungen teuer, Gut hat aber genug Info, um vorsichtig zu sein.

### tb-12-schattenspiel (z −0,28, P80) – OK MIT ANMERKUNGEN
- **Böse optimal:** Spy kennt Slayer, Virgin, Ravenkeeper, Monk; Poisoner vergiftet den Slayer am Tag seines Claims oder den Undertaker; Imp meidet den Ravenkeeper und tötet den Monk. Spy-gestützte Bluffs (Washerwoman/Chef) halten bis ins Finale.
- **Gut optimal:** Librarian, Investigator, Virgin-Test an Tag 1; danach nur noch Undertaker – und der braucht Hinrichtungen und ist vergiftbar. Der „Fortune Teller“ ist der Drunk. Gut gewinnt hier vor allem über einen glücklichen Slayer-Schuss (ohne Scarlet Woman sofortiger Sieg).
- Das ist genau das Muster aus Praxistest 1 („ab Nacht 2 keine laufende Info“), nur knapp am Lint `tb-no-repeating-info` vorbei, weil der Undertaker zählt. Ich halte die Variante für böser als z −0,28 – für „experte“ aber noch vertretbar, weil Slayer/Virgin harte Ausstiege bieten.
- **Optionaler Tausch:** Monk → Empath ergibt z **+0,02**, P80. Nur ohne den Empath-Tausch bei `tb-12-einsteiger` (sonst E-SIMILAR); ich ziehe den Einsteiger-Tausch vor.

### Feedback zur Heuristik
- `tb-no-repeating-info` greift nicht, sobald der Undertaker im Spiel ist. Vorschlag für einen Hint: „weder Empath noch Fortune Teller und Poisoner oder Spy im Spiel“, Verschiebung −1 (≈ −0,3 z). Betroffen wären 12-schattenspiel, 14-schuss-im-nebel und 15-wachsame-stadt.

## Regelprüfung (Runde 2)

Prüfer: regel-pruefer · Basis: `git show HEAD -- setups/` (5cb0c00) · Validator `python3 -m botc validate ../setups/trouble-brewing -v`: 0 Fehler, 0 Warnungen, nur Hints.

### tb-12-einsteiger (geändert: Soldier → Empath, Drunk als Chef) – BESTANDEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7 TF (librarian, investigator, empath, fortuneteller, undertaker, ravenkeeper, virgin) / 2 O / 2 M / 1 D = 12 | [Setup](https://wiki.bloodontheclocktower.com/Setup) |
| Drunk-Scheinrolle | Chef – nicht im Spiel, nicht als Bluff; in bluffs.notes benannt | [Drunk](https://wiki.bloodontheclocktower.com/Drunk) |
| Bluffs | Washerwoman, Mayor, Butler (+Soldier) – gut, nicht im Spiel; Butler bei 2 Outsidern begründet | – |
| Nacht 1 | Poisoner → Librarian → Investigator → Drunk(Chef) → Empath → Fortune Teller ✓ | regeldetails.md |
| Recluse-Registrierung | Investigator, Empath, Fortune Teller, Undertaker, Ravenkeeper – alle im Spiel ✓ | [Recluse](https://wiki.bloodontheclocktower.com/Recluse) |
| rationale | keine veralteten Sätze (Soldier nur im Überarbeitungsvermerk) | – |

### tb-12-heilige-trunkenheit – BESTANDEN
| Befund Runde 1 | Ergebnis | Beleg |
|---|---|---|
| Drunk-Slayer „verrät, wer nicht der Dämon ist“ | behoben: „scheitert immer – auch auf den Dämon – und kann Gut auf eine falsche Fährte führen“ | [Drunk](https://wiki.bloodontheclocktower.com/Drunk) |
| Tip steuerte das Gift | behoben: „Ein vergifteter Saint lässt Gut bei seiner Hinrichtung nicht verlieren.“ | [Saint](https://wiki.bloodontheclocktower.com/Saint) |

Kosmetisch: Die rationale-Zeile ist nach der Korrektur überlang und hat drei Gedankenstriche hintereinander; mit `python -m botc fmt` umbrechen, Einschub besser in Klammern.

### tb-12-schattenspiel – unverändert (nur Metriken) – BESTANDEN


---

# Ergänzung 2026-12-15: drei weitere Varianten (Runde 1)

## Balance-Kritik (Ergänzung: neue Varianten)

Kennzahlen: `cd tools && python -m botc score ../setups/trouble-brewing/12-spieler.yaml`

### tb-12-ohne-gift (einsteiger) – z = +1,16, P28
- **Gut optimal:** Washerwoman, Chef und Fortune Teller ab Nacht 1, Monk und Undertaker ab Nacht 2, Mayor fürs Finale. Fast alle Infos stimmen. Gut hat bis Tag 2 meist zwei, drei harte Kandidaten.
- **Böse optimal:** Der Spy liest das Grimoire und liefert dem Imp einen perfekten Bluff (Investigator mit echten Namen). Der Imp meidet Ravenkeeper und Mayor und tötet in Nacht 2 den Fortune Teller. Die Scarlet Woman fängt die erste Imp-Hinrichtung ab. Gut klar vorn, für eine Lernrunde vertretbar.
- **Spy in einer Einsteigerrunde:** Bei 12 Spielern ist der Spy nicht erzwungen (anders als bei 13 ohne Baron). Ein neuer Spieler, der das ganze Grimoire lesen und daraus Bluffs ableiten soll, ist überfordert und hält die Nacht auf. Der TPI-Startbeutel kommt ohne Spy aus. Spy-Ravenkeeper (Hinweis) macht den Ravenkeeper fast wirkungslos.
- **Titel nicht unterscheidend:** „Ohne Gift“ trifft auch auf tb-12-armenhaus und tb-13-spiegelkabinett zu. Starke Nähe zu tb-11-nachtschicht (Jaccard 0,50) und tb-13-totenwache (0,53): Einsteiger-Schablone, siehe Block-Bericht.
- Empfehlung: In den tips ergänzen, dass der Spy das Grimoire nur mit festem Zeitlimit sieht und nicht alles verwerten muss. Den Titel schärfen, z. B. „Der Säufer in der Bibliothek“.
- **Urteil: OK MIT ANMERKUNGEN**

### tb-12-armenhaus (fortgeschritten) – z = −0,55, P28
- **Komplexität P28 ist unrealistisch niedrig.** Sie entsteht, weil die Heuristik Rollen einzeln summiert und vier Outsider (je 1–2 Punkte) zwei Townsfolk ersetzen. Tatsächlich muss der Storyteller den Recluse gegenüber vier Inforollen dosieren, falsche Undertaker-Rollen erfinden, den Butler überwachen und den Saint ohne Gift-Ausweg verwalten. Die Spieler müssen Outsider zählen. Gefühlt liegt das zwischen P60 und P70. Für fortgeschritten ist das noch vertretbar (Profil 25–80), aber am oberen Rand, nicht am unteren.
- **Balance: Ich sehe Gut näher an ausgeglichen als die Heuristik.** Bei 12 Spielern mit Baron sind zwangsläufig alle vier TB-Outsider im Spiel. Böse kann also keinen Outsider bluffen. Butler, Recluse und Saint melden sich als Outsider und sind damit praktisch entlastet. Neun Townsfolk-Claims stehen dann sechs möglichen gegenüber (fünf echte und der Drunk). Mit Librarian, Investigator, Chef, Empath und Fortune Teller ohne Gift hat Gut ein starkes Zählargument.
- **Böse optimal:** Der Imp blufft Washerwoman und bestätigt einen Minion als Townsfolk. Böse drängt auf einen Outsider, der laut Recluse-Registrierung böse wirkt, in der Hoffnung, dass es der Saint ist. Die Scarlet Woman fängt die erste Imp-Hinrichtung ab.
- **Wiederholung:** Mit tb-13-spiegelkabinett (gleiche Stufe, Nachbarzahl) teilt sie Baron, Scarlet Woman, Drunk, Recluse, Librarian, Investigator, Chef, Empath und Fortune Teller (Jaccard 0,64). Beide haben dazu `drunk_as: undertaker`, ebenso tb-09-einsteiger. Mit tb-11-heiliger-unter-verdacht ist die Nähe 0,50.
- Empfehlung: `drunk_as: washerwoman` (probeweise unverändert z = −0,55, P28). Drunk-als-Washerwoman kommt im Block nie vor, und die Ähnlichkeit zu tb-13-spiegelkabinett sinkt im Spielgefühl. Folge: In den Bluffs Washerwoman durch Undertaker ersetzen.
- **Urteil: OK MIT ANMERKUNGEN**

### tb-12-klingen-im-dunkeln (experte) – z = −0,24, P67
- **Böse optimal:** Der Poisoner vergiftet in Nacht 1 noch blind. Ab Nacht 2 kennt Böse über den Spy Slayer, Saint, Mayor und Soldier. Der Poisoner legt sich vorbeugend auf den Slayer, der Imp meidet Mayor und Soldier und tötet den Undertaker. Gleichzeitig baut Böse Druck auf den Saint auf. Dagegen hat Gut nur Investigator und Chef aus Nacht 1.
- **Gut optimal:** Der Slayer muss an Tag 1 schießen, bevor der Spy ihn kennt. Danach trägt der Schutz (Monk, Soldier, Mayor-Umleitung) das Spiel lang, damit sich Undertaker-Infos sammeln. Ich sehe Böse deutlicher vorn als z = −0,24. Die Quittierung von tb-spy-saint („die Heuristik rechnet es ein“) ist etwas zirkulär, für experte aber akzeptabel.
- **Wiederholung innerhalb der 12er-Experten:** Mit tb-12-schattenspiel teilt sie Investigator, Undertaker, Monk, Slayer, Poisoner und Spy. Zwei von drei Experten-Ideen bei 12 laufen damit über „Poisoner + Spy + Slayer“. Das ist auch der wiederkehrende Kern bei 10 und 11 (Block-Bericht).
- **Saint in drei von sechs 12er-Beuteln** (heilige-trunkenheit, armenhaus, klingen-im-dunkeln). Bei armenhaus ist er durch den Baron erzwungen.
- Für die Abwechslung wäre ein Minion-Paar ohne Poisoner wünschenswert. Bei 12 bleiben dafür nur Spy + Scarlet Woman, das schwächt die Idee. Deshalb kein Pflichttausch. Die Häufung sollte aber bei der nächsten Erzeugung (16–20 bzw. andere Blöcke) berücksichtigt werden.
- **Urteil: OK MIT ANMERKUNGEN**

### Feedback zur Heuristik
- Komplexität: Recluse und Spy sollten mit der Zahl der betroffenen Inforollen wachsen, der Drunk mit der Art der Scheinrolle (eine falsche Undertaker-Rolle zu erfinden ist mehr Arbeit als ein falscher Slayer). Ein Lint „baron + alle Outsider im Spiel → Böse kann keinen Outsider bluffen“ mit positivem Shift für Gut würde tb-12-armenhaus realistischer bewerten.


## Regelprüfung (Ergänzung: neue Varianten)

Geprüft: `tb-12-ohne-gift`, `tb-12-armenhaus`, `tb-12-klingen-im-dunkeln`.
Befehl: `cd tools && python -m botc validate ../setups/trouble-brewing/12-spieler.yaml -v` → 0 Fehler, 1 Warnung (tb-spy-saint bei klingen-im-dunkeln, quittiert). Hints: ohne-gift (tb-spy-ravenkeeper), klingen (tb-spy-soldier).
Basisverteilung 12 Spieler: 7 TF / 2 OS / 2 M / 1 D. Traveller: 0.

### tb-12-ohne-gift – ÜBERARBEITEN (Kleinigkeit)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7 TF / 2 OS (butler, drunk) / 2 M / 1 D – korrekt | – |
| drunk_as | librarian – nicht im Spiel, nicht als Bluff | validate |
| Bluffs | investigator, empath, soldier – nicht im Spiel | – |
| Nacht 1 | WW → Drunk(Librarian) → Chef → FT → Butler → Spy – korrekt | – |
| FT: falsches Ja nur vom Red Herring | korrekt (kein Recluse, kein Poisoner) | regeldetails.md |
| Spy für Undertaker/Ravenkeeper (auch tot) | korrekt | [Spy](https://wiki.bloodontheclocktower.com/Spy) |
| rationale: „Fortune Teller, **Monk** und Butler jede Nacht“ | **falsch für Nacht 1**: Monk wacht erst ab Nacht 2 (watch_out sagt es richtig) | [Monk](https://wiki.bloodontheclocktower.com/Monk), regeldetails.md |
| „Anders als Spurensuche (Poisoner, Recluse)“ | stimmt | 12-spieler.yaml |

Korrektur: in `rationale` „Fortune Teller und Butler jede Nacht, Monk ab Nacht 2“.

### tb-12-armenhaus – BESTANDEN (mit Anmerkung)

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Baron +2 OS: 5 TF / 4 OS (butler, drunk, recluse, saint) / 2 M / 1 D – korrekt | [Baron](https://wiki.bloodontheclocktower.com/Baron) |
| drunk_as | undertaker – nicht im Spiel, nicht als Bluff | – |
| Bluffs | washerwoman, monk, soldier – nicht im Spiel; kein Outsider-Bluff, begründet | – |
| Nacht 1 | Librarian → Investigator → Chef → Empath → FT → Butler – korrekt; Drunk-Undertaker nicht in N1 | – |
| Saint ohne Poisoner nie vergiftet | korrekt (Drunk ist Undertaker, nicht Saint) | [Saint](https://wiki.bloodontheclocktower.com/Saint) |
| Librarian benennt einen Outsider sicher | korrekt (kein Spy, kein Gift) | – |
| Recluse für Investigator/Chef/Empath/FT | korrekt | [Recluse](https://wiki.bloodontheclocktower.com/Recluse) |
| „einziges 12er-Setup ohne Poisoner und mit Baron“ | stimmt (ohne-gift hat keinen Baron) | 12-spieler.yaml |

Anmerkung: Tipp „ansagen, dass jede Hinrichtung endgültig ist“ ohne Regelgehalt (optional streichen).

### tb-12-klingen-im-dunkeln – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7 TF / 2 OS (butler, saint) / 2 M / 1 D – korrekt | – |
| Bluffs | washerwoman, librarian, empath – nicht im Spiel | – |
| Nacht 1 | Poisoner → Investigator → Chef → Butler → Spy – korrekt | – |
| Spy nie Dämon → Slayer wirkungslos; vergifteter Slayer verbraucht | korrekt | [Spy](https://wiki.bloodontheclocktower.com/Spy), [Slayer](https://wiki.bloodontheclocktower.com/Slayer) |
| Soldier/Monk vergiftet, Gift tötet nie | korrekt | regeldetails.md |
| Saint vergiftet → nichts | korrekt | [Saint](https://wiki.bloodontheclocktower.com/Saint) |
| Quittierung tb-spy-saint | ehrlich: Lint hat `shift: -1.5`, ist also in balance_z (-0.24) enthalten; Experten-Einstufung passt | data/scripts/trouble-brewing/lints.yaml |


# Ergänzung 2026-12-15: Runde 2

## Balance-Kritik (Ergänzung, Runde 2)

### tb-12-ohne-gift – Titel „Der Säufer in der Bibliothek“
- Der Titel passt (`drunk_as: librarian`, im Block 8–13 die einzige Librarian-Scheinrolle) und ist eindeutig. Die Begründung zu den Weckmomenten wurde nebenbei korrigiert (Monk ab Nacht 2), das ist richtig. Die ID `ohne-gift` bleibt unspezifisch, nur kosmetisch.
- **Urteil: OK**


## Regelprüfung (Ergänzung, Runde 2)

Befehl: `cd tools && python -m botc validate ../setups/trouble-brewing/12-spieler.yaml -v` → 0 Fehler, 1 Warnung (klingen-im-dunkeln, quittiert; nicht Gegenstand dieser Runde).

### tb-12-ohne-gift – Der Säufer in der Bibliothek

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 12 Spieler: 7 TF / 2 OS (butler, drunk) / 2 M / 1 D, 0 Traveller – unverändert korrekt | data/rules/player-counts.yaml |
| Runde-1-Befund „Monk jede Nacht“ | behoben: „Fortune Teller und Butler jede Nacht, Monk ab Nacht 2“ | [Monk](https://wiki.bloodontheclocktower.com/Monk) |
| Titel | geändert, ohne Regelgehalt; Drunk als Librarian passt | – |

**Urteil: BESTANDEN.**
