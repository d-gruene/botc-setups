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
