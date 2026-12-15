# Prüfbericht Trouble Brewing – Ergänzung 8–13 (je drei weitere Varianten)

## Balance-Kritik – Abwechslung über 8–13 (neue Varianten)

Grundlage: Rollenzählung über alle 36 Beutel (18 geprüft + 18 neu) und paarweiser Jaccard-Vergleich
(Nicht-Dämon-Rollen) zwischen benachbarten Spielerzahlen. Skript ad hoc, nicht im Repo.

### Lieblingsrollen der neuen Varianten (Anzahl in 18 neuen / in 18 geprüften)
| Rolle | neu | alt | Bewertung |
|---|---|---|---|
| Butler | **11** | 2 | Deutliche Schlagseite. In 4 von 6 neuen Einsteigern (08, 09, 11, 12) ist er „der harmlose Outsider“. In 6 von 9 Baron-Beuteln des Blocks. Der Recluse als Alternative scheitert bei Einsteigern an der Komplexität (Probetausch: P71/P76). |
| Mayor | **10** | 7 | Bei 10 in allen drei neuen Varianten. Bei 13 in 4 von 6, bei 9 und 12 je 3 von 6. |
| Undertaker | 13 | 12 | Insgesamt in 25 von 36 Beuteln. Kernrolle, aber zu dominant. |
| Empath | 12 | 13 | 25 von 36. Wie Undertaker. |
| Soldier | **2** | 4 | Am seltensten (6 von 36), obwohl er für Einsteiger und als Schutzrolle gut passt. |
| Slayer, Saint | 5 / 5 | 6 / 3 | Saint in 3 von 6 12er-Beuteln. |

### Wiederkehrende Ideen
1. **Cluster „Poisoner + Spy + Slayer (+ Virgin + Undertaker)“:** tb-10-showdown, **tb-11-falsche-faehrten**, tb-12-schattenspiel, **tb-12-klingen-im-dunkeln**, **tb-13-ohne-netz**. Höchster Nachbarwert im Block: tb-11-falsche-faehrten ↔ tb-12-schattenspiel = 0,62, und das bei unterschiedlichem Schwierigkeitsgrad. → Korrektur an tb-11-falsche-faehrten (siehe balance-11).
2. **„Slayer gegen Scarlet Woman, Zeitpunkt des Schusses“:** tb-08-letzte-kugel und tb-10-kopfgeld mit gleichem Kern (Washerwoman, Undertaker, Ravenkeeper, Slayer, Scarlet Woman) und fast gleicher Begründung.
3. **Einsteiger-Schablone** „Starter-Info + Empath + Undertaker + Monk + Ravenkeeper + Mayor + Butler + Scarlet Woman/Poisoner“: tb-10-einsteiger ↔ tb-11-nachtschicht 0,58, tb-11-nachtschicht ↔ tb-12-ohne-gift 0,50, tb-12-ohne-gift ↔ tb-13-totenwache 0,53, tb-10-minion-jagd ↔ tb-11-einsteiger 0,58.
4. **Baron mit Saint/Recluse/Butler und Empath/Fortune Teller:** tb-11-barons-gefolge, tb-11-heiliger-unter-verdacht, tb-12-armenhaus, tb-13-spiegelkabinett. tb-12-armenhaus ↔ tb-13-spiegelkabinett = 0,64, gleiche Stufe. 9 von 36 Beuteln haben einen Baron, davon 7 von 12 Experten-Beuteln. „Experte = Baron“ wird zur Formel.
5. **Drunk-Scheinrollen:** Slayer dreimal in Folge (10 neu, 11, 12), Undertaker dreimal (09, 12 neu, 13 neu), Monk zweimal (09 neu, 11). Washerwoman, Ravenkeeper, Virgin, Soldier und Mayor kommen nie vor.
6. **Titel:** „Der Baron und sein Gefolge“ (08 neu), „Des Barons Gefolge“ (11) und „Gift und Gefolge“ (13) sind zu ähnlich. „Ohne Gift“ (12 neu) passt auch auf drei andere neue Beutel.

### Positiv (knapp)
- Die Paare gleicher Schwierigkeit innerhalb einer Spielerzahl sind fast überall eigenständig (Jaccard ≤ 0,38). Ausnahme ist tb-13-totenwache ↔ tb-13-einsteiger (0,60), das ist bei 13 strukturell bedingt. Die von den Designern gemeldeten knappen Abstände (tb-08-letzte-kugel, tb-09-bollwerk) betreffen nur die Kennzahlen, nicht die Rollen (0,27 bzw. 0,07).

### Aufträge an den Designer (Block)
- Pflicht: die drei ÜBERARBEITEN-Varianten (tb-09-vertauschte-masken (vormals tb-09-doppelte-krone), tb-10-minion-jagd, tb-11-falsche-faehrten). Zusammen bauen sie die Cluster 1 und 3 und das Mayor-Übergewicht bei 10 ab.
- Empfohlen: tb-10-doppelt-benebelt `drunk_as: washerwoman`, tb-12-armenhaus `drunk_as: washerwoman` (alternativ eine andere bisher ungenutzte Scheinrolle). Probeweise ist z jeweils unverändert. Titel von tb-08-baron-und-gefolge und tb-12-ohne-gift ändern.
- Für künftige Blöcke: Soldier und Ravenkeeper als Drunk-Scheinrolle sowie Experten-Ideen ohne Baron gezielt einplanen.

### Feedback zur Heuristik
- Eine Abwechslungs-Kennzahl fehlt im Tooling. Ein `coverage`-Zusatz, der Rollenhäufigkeit je Block und den maximalen Jaccard zu Nachbarzahlen ausgibt, hätte die Cluster 1–4 automatisch gezeigt.
- Mehrere Probetausche scheitern knapp am Profil (z = +0,82/+0,85 gegen Obergrenze 0,75 bei fortgeschritten). Das schmale Fortgeschrittenen-Band drängt Designer zu immer gleichen „sicheren“ Kombinationen.


## Regelprüfung (Ergänzung, Runde 3 – Abschluss)

Geprüft: nur der Diff `git show HEAD -- setups/` (Commit 480d54f „TB 08-13: Prüfung Runde 2 und Korrekturen“).
Befehl: `cd tools && python -m botc validate ../setups/trouble-brewing/<NN>-spieler.yaml -v` für 09–13 →
jeweils 0 Fehler; Warnungen nur tb-spy-saint (09 vertauschte-masken, 12 klingen-im-dunkeln) und P-COMPLEXITY
(13 totenwache), alle quittiert.

### tb-09-vertauschte-masken

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung 9 Spieler | 5 TF / 2 OS / 1 Minion / 1 Dämon, kein Modifikator – korrekt | player-counts |
| ID-Umbenennung | konsistent im Setup; alte ID nur noch in historischen Berichten (`reviews/trouble-brewing/09-spieler.md`) | grep |
| „Spy wird zum Imp, sofern er lebt – unabhängig von der Zahl der Lebenden“ | korrekt (lebender Minion, keine Lebenden-Bedingung) | Wiki Imp |
| „sofort wecken; ab dann kein Grimoire mehr“ | korrekt (Wecken in derselben Nacht; Spy-Fähigkeit geht mit dem Rollenwechsel verloren) | Wiki Imp |
| Neuer Tipp: Spy-Saint-Claim, nicht eingreifen | keine Regelbehauptung, Strategiehinweis; konsistent | – |

Urteil: **BESTANDEN**

### tb-10-minion-jagd

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung 10 Spieler | 7 / 0 / 2 / 1 – korrekt | player-counts |
| Bluffs nicht im Spiel | librarian, undertaker, mayor, washerwoman, virgin – keine im Spiel, kein Outsider-Bluff | Setup |
| Monk: ab Nacht 2, nicht selbst, vergiftet wirkungslos | korrekt | Wiki Monk, regeldetails |
| Monk vor Imp in der Nachtreihenfolge; Schutz nur gegen Dämon, nur diese Nacht | korrekt | Wiki Monk (SAFE-Token bis Tagesanbruch) |
| Nacht 1 ohne Monk | korrekt | Wiki Monk |
| Rationale „Anders als Volle Information“ | kein Regelinhalt | – |
| Bluff-Hinweis Virgin: „Nominiert ein Townsfolk den angeblichen Virgin und niemand stirbt, ist der Bluff aufgeflogen.“ | überzeichnet: Ein Poisoner ist im Spiel (vergiftete echte Virgin löst nicht aus), und die Gruppe weiß nicht sicher, ob der Nominierende Townsfolk ist | Wiki Virgin |

Urteil: **BESTANDEN MIT ANMERKUNGEN**. Formulierungsvorschlag: „Nominiert ein angeblicher Townsfolk den
angeblichen Virgin und niemand stirbt, gerät der Bluff unter Druck; erklären lässt sich das nur mit Gift
oder einem bösen Nominierer.“

### tb-11-falsche-faehrten

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung 11 Spieler | 7 / 1 / 2 / 1 – korrekt | player-counts |
| SW nach Imp-Hinrichtung: in der folgenden Nacht wecken, „You are“ + Imp-Token | korrekt | Wiki Scarlet Woman („That night, wake the new Imp …“) |
| Sprung durch Imp-Selbstmord: sofort wecken, handelt in dieser Nacht nicht | korrekt | Wiki Imp („does not act that same night“) |

Urteil: **BESTANDEN**

### tb-11-heiliger-unter-verdacht

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Baron +2: 5 / 3 / 2 / 1 – korrekt | player-counts |
| „gesunder Saint hingerichtet → Sieg für Böse“ | korrekt; Einschränkung „gesund“ passt zum Poisoner | Wiki Saint, regeldetails |

Urteil: **BESTANDEN**

### tb-12-armenhaus

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Baron +2: 5 / 4 / 2 / 1 – korrekt | player-counts |
| „Hinrichtung des Saint beendet das Spiel mit Sieg für Böse“ | korrekt; ohne Poisoner keine Vergiftung möglich, daher keine Einschränkung nötig | Wiki Saint |
| „auch der Butler-Meister verrät nichts“ | keine Regelbehauptung, aber missverständlich (meint: Storyteller gibt keinen Hinweis, falls der Butler den Saint als Meister wählt) | – |

Urteil: **BESTANDEN MIT ANMERKUNGEN** (optional: „…auch nicht, wenn der Butler den Saint als Meister wählt.“)

### tb-13-totenwache

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung 13 Spieler | 9 / 0 / 3 / 1 – korrekt | player-counts |
| Ersatzopfer vom Monk geschützt oder tot → niemand stirbt | korrekt | Wiki Mayor („that player does not die tonight“) |
| „einen Soldier gibt es hier nicht“ | korrekt (Soldier nicht im Beutel) | Setup |
| Ravenkeeper wacht bei umgeleitetem Tod auf | korrekt (Nachttod genügt), Mayor-Seite schweigt dazu | Wiki Ravenkeeper |

Urteil: **BESTANDEN**


Die beiden Formulierungsvorschläge (tb-10-minion-jagd bluffs.notes, tb-12-armenhaus tips) wurden wörtlich übernommen; danach status: geprueft für alle 18 neuen Varianten.
