# Prüfbericht Bad Moon Rising – 12 Spieler

## Balance-Kritik

Kennzahlen: einsteiger z=+0,32 / P27 · pate z=−0,11 / P52 · wahnsinnige-nacht z=−0,25 / P76.

### bmr-12-einsteiger „Mondsüchtig“ (Po, Assassin, Mastermind, Tinker, Moonchild)
- **Böse optimal:** In Nacht 2 lädt der Po auf, in Nacht 3 tötet er drei Spieler, dazu kommt der Assassin. Bis zu vier Tote in einer Nacht, plus ein vom Storyteller ausgelöster Tinker-Tod und ein Moonchild-Opfer. In einer 12er-Runde kann eine einzige Nacht das Spiel entscheiden. Für Einsteiger ist das sehr schwankend.
- **Gut optimal:** Verlässliche Info kommt nur von Grandmother (einmalig) und Chambermaid. Gut muss die ruhige Ladenacht als Warnsignal lesen; Neulinge erkennen das selten. Der Sailor kann sich selbst schützen, Courtier auf „Po“ nach der ersten Ladenacht verhindert den Dreifach-Kill.
- **Pacifist bei Neulingen:** Ein Guter überlebt die Hinrichtung, sieht aus wie ein Devil's-Advocate-Effekt und erzeugt falsche Verdächtigungen. Der Devil's Advocate ist zwar nicht im Spiel, aber Neulinge kennen den Unterschied nicht. Bei Einsteigern ist der Pacifist eher Ablenkung als Hilfe.
- Tinker und Moonchild zusammen: zwei Outsider, deren Tod Chaos bringt. In der Summe ist der Beutel zufälliger, als z=+0,32 vermuten lässt.
- **Urteil: OK MIT ANMERKUNGEN.** Pacifist → Gambler (z +0,32 → +0,04, Komplexität P27 → P11). Damit hätte Gut drei Info-Rollen statt zwei. Bluffs anpassen: Innkeeper, Fool, Tea Lady.

### bmr-12-pate „Der Pate“ (Zombuul, Godfather −1, Mastermind, Goon)
- **Böse optimal:** Der Godfather nimmt einen Outsider weg, übrig bleibt nur der Goon. Sein Zusatzkill wirkt also höchstens dann, wenn Gut tagsüber den Goon hinrichtet, realistisch also einmal pro Spiel. Damit ist der Godfather hier fast ein reiner Info-Minion („es gibt nur den Goon“). Der Zombuul tötet nur nach todlosen Tagen. Böse hat praktisch keine Tötungsmaschine.
- **Gut optimal:** Gut richtet täglich hin, dann tötet der Zombuul nie. Grandmother, Chambermaid, Gambler und Gossip liefern reichlich Info, der Professor holt verlorene Rollen zurück. Pacifist und Fool erzeugen allerdings todlose Tage, die dem Zombuul helfen. Gut sollte also aufpassen, gute Spieler nicht „zu sicher“ hinzurichten.
- Nach meinem Urteil eher gut-lastig. z=−0,11 rechnet dem Godfather Macht 3 an, obwohl er mit einem einzigen Outsider kaum auslöst. Das ist ein klarer Fall von Heuristik vs. Interaktion.
- Den Goon als einzigen Outsider erfährt der Godfather direkt. Böse weiß also sofort, wen es nachts nicht wählen sollte. Das schwächt den Goon zusätzlich.
- **Urteil: ÜBERARBEITEN.** Goon → Tinker (z −0,11 → +0,18, P52 → P27; im Profil 'fortgeschritten'). Der Tinker kann jederzeit sterben, auch tagsüber. Damit hat der Storyteller einen Hebel, den Godfather-Kill auszulösen. Wichtiger noch: Gut kann einen verdächtigen „Tinker“ nicht gefahrlos hinrichten. Alternativ: Godfather +1 (6 TF, Goon/Tinker/Moonchild), dann z=−1,84 und außerhalb des Profils, nicht empfohlen.

### bmr-12-wahnsinnige-nacht „Zwei Schlünde“ (Shabaloth, Assassin, Devil's Advocate, Goon, Lunatic als Shabaloth)
- **Böse optimal:** Der Shabaloth kopiert die Ziele des Lunatic (er kennt sie) und tötet genau diese. Der Lunatic ist dann überzeugt, und Gut sieht einen glaubwürdigen „zweiten Dämon“, der sich selbst opfert. Dazu ab Nacht 2 bis zu 3 Tote (2 + Assassin) und der Devil's Advocate gegen Hinrichtungen. Rechnung: 12 → 11 → 8 → 7 → 5 → 4 (Tag 3) → Finale ab Tag 4.
- **Gut optimal:** Wenig Schutz: nur Sailor (schützt sich nur selbst) und Pacifist; kein Innkeeper, keine Tea Lady, kein Exorcist. Info: Chambermaid und Gambler. Die Rettung liegt beim Courtier: Er nennt „Shabaloth“, sobald das Muster mit zwei Toten erkennbar ist, und legt den echten Dämon drei Nächte lahm, egal wer es ist. Der Minstrel nach einer Minion-Hinrichtung ist die zweite Bremse.
- Goon und Lunatic sind zwei Outsider mit Fehlinformation. Die Chambermaid kann durch den Goon betrunken werden, der Gambler stirbt bei Fehlern. Gut ist hier sehr abhängig von einem perfekten Courtier-Einsatz. Ohne ihn halte ich das Spiel für deutlich böse-lastig, auch wenn z=−0,25 Ausgeglichenheit anzeigt.
- **Urteil: OK MIT ANMERKUNGEN.** Pacifist → Tea Lady (z −0,25 → +0,04). Achtung: Die Komplexität fällt dann auf P52 und damit unter das Experten-Profil (55–100). Wer tauscht, muss die Lint-Meldung bewusst quittieren oder an anderer Stelle Komplexität ergänzen. Ohne Tausch: In die Storyteller-Notizen gehört, dass der Courtier den Dämon-Charakter und nicht den Spieler wählt.

### Feedback zur Heuristik
- Der Godfather mit −1 und einem einzelnen Nicht-Tinker-Outsider wird mit Macht 3 überbewertet (12-pate). Details und weitere Punkte: `reviews/bad-moon-rising/block-11-15.md`.

## Regelprüfung

Geprüft von `regel-pruefer` am 2026-12-15. Werkzeug: `python -m botc validate ../setups/bad-moon-rising -v` → 0 Fehler, 0 Warnungen; Hinweis `bmr-courtier-minstrel` (einsteiger, wahnsinnige-nacht). Nacht-1-Listen stimmen mit `python -m botc nightorder` überein.
Basisverteilung 12 Spieler: 7 Townsfolk / 2 Outsider / 2 Minions / 1 Dämon ([Setup](https://wiki.bloodontheclocktower.com/Setup)). Keine Traveller.

### bmr-12-einsteiger – Mondsüchtig

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok (1 Hinweis) | s. o. |
| Verteilung | kein Modifikator → 7 TF, 2 OS (Tinker, Moonchild), 2 M, 1 D (Po) – passt | Setup |
| Traveller | 0 – korrekt | – |
| Nacht 1 | Minion-Info → Dämon-Info → Sailor → Courtier → Grandmother → Chambermaid – vollständig, korrekt; Po, Assassin, Professor wachen nicht | [Po](https://wiki.bloodontheclocktower.com/Po), [Sailor](https://wiki.bloodontheclocktower.com/Sailor) |
| Po | korrekt (keine Wahl → nächste Nacht drei). Nacht 1 zählt nicht als „niemand gewählt“ – ggf. ergänzen | Po |
| Sailor | korrekt, der Storyteller entscheidet, wer betrunken ist | Sailor |
| Assassin | korrekt; Liste nennt Tea Lady, Innkeeper, Fool – nicht im Spiel, aber als Bluffs vorgesehen, daher vertretbar | [Assassin](https://wiki.bloodontheclocktower.com/Assassin) |
| Moonchild, Mastermind, Tinker | korrekt | [Moonchild](https://wiki.bloodontheclocktower.com/Moonchild), [Mastermind](https://wiki.bloodontheclocktower.com/Mastermind), [Tinker](https://wiki.bloodontheclocktower.com/Tinker) |
| Bluffs | Innkeeper, Fool, Gambler (+ Tea Lady) – gut, nicht im Spiel | – |

**Urteil: BESTANDEN** (optional: „Nacht 1 zählt beim Po nicht als Nacht ohne Wahl“).

### bmr-12-pate – Der Pate

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok | s. o. |
| Verteilung | Godfather −1 OS → 8/1/2/1; tatsächlich 8 TF, 1 OS (Goon), 2 M, 1 D (Zombuul) – passt; Zählangabe „8 Townsfolk, 1 Outsider, 2 Minions, 1 Dämon“ nachgezählt – korrekt | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller | 0 – korrekt | – |
| Nacht 1 | Minion-Info → Dämon-Info → Godfather → Grandmother → Chambermaid – vollständig, korrekt | Godfather |
| Godfather | korrekt (nur Outsider-Tod am Tag, höchstens ein Kill). „z. B. Tinker“: kein Tinker im Spiel, einziger Outsider ist der Goon – Beispiel auf Goon umstellen | Godfather |
| Zombuul | **ungenau**: „eine Hinrichtung zählt als Tod“. Mit Pacifist und Fool im Spiel überleben Hingerichtete regelmäßig, und dann war es ein Tag ohne Tod: Der Zombuul darf töten | [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul), [Pacifist](https://wiki.bloodontheclocktower.com/Pacifist), [Fool](https://wiki.bloodontheclocktower.com/Fool) |
| Mastermind, Goon | korrekt (Goon: Dauer „bis zur Abenddämmerung“ fehlt) | [Goon](https://wiki.bloodontheclocktower.com/Goon) |
| Bluffs | Sailor, Innkeeper, Courtier (+ Tea Lady) – gut, nicht im Spiel | – |

**Urteil: BESTANDEN MIT ANMERKUNGEN** – Zombuul-Satz präzisieren: „Eine Hinrichtung zählt nur, wenn der Hingerichtete tatsächlich stirbt (nicht bei Rettung durch Pacifist oder Fool).“ Beim Godfather „z. B. Tinker“ durch „hier: der Goon“ ersetzen.

### bmr-12-wahnsinnige-nacht – Zwei Schlünde

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok (1 Hinweis) | s. o. |
| Verteilung | 7 TF, 2 OS (Goon, Lunatic), 2 M, 1 D (Shabaloth) – passt; `lunatic_as: shabaloth` gesetzt | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |
| Traveller | 0 – korrekt | – |
| Nacht 1 – Reihenfolge | Minion-Info → Lunatic → Dämon-Info → Sailor → Courtier → Devil's Advocate → Chambermaid – korrekt | Lunatic |
| Nacht 1 – Lunatic | **FEHLER**: „sein Angriffsziel merken“. Der Shabaloth handelt in Nacht 1 nicht („each night*“), also wählt auch der Lunatic-„Shabaloth“ kein Ziel. Ein Wecken zur Zielwahl würde ihm verraten, dass er der Lunatic ist | Lunatic, [Shabaloth](https://wiki.bloodontheclocktower.com/Shabaloth) |
| Nacht 1 – Dämon-Info | unvollständig: Der Dämon sieht in Nacht 1 auch das Lunatic-Token und den Lunatic-Spieler | Lunatic |
| Rationale | „Gut sieht zwei ‚Shabaloths‘“ ist sachlich falsch: Niemand sieht etwas. Der Lunatic hält sich für den Shabaloth, Gut erfährt das nicht | Lunatic |
| Shabaloth, Assassin, Devil's Advocate, Goon, Sailor, Courtier | korrekt (Goon: Dauer fehlt) | Wiki |
| Bluffs | Innkeeper, Tea Lady, Fool (+ Grandmother) – gut, nicht im Spiel | – |

**Urteil: DURCHGEFALLEN** – Korrektur:
1. Nacht-1-Punkt Lunatic: „Lunatic - wie den Dämon (Shabaloth) wecken: beliebige Spieler als seine Minions zeigen, drei Bluffs zeigen. Kein Angriffsziel, weil der Shabaloth in Nacht 1 nicht handelt.“
2. Dämon-Info um „und den Lunatic (Token und Spieler)“ ergänzen.
3. Rationale: „Ein Lunatic hält sich ebenfalls für den Shabaloth; nur der echte tötet.“

## Regelprüfung (Runde 2)

Geprüft: `python3 -m botc validate ../setups/bad-moon-rising -v` → 0 Fehler, 0 Warnungen (nur Hinweise); Diff `git diff 14971e1 HEAD -- setups/`; Nacht-1-Listen mit `python3 -m botc nightorder` verglichen (alle gleich); Verteilung und Bluffs (gut, nicht im Spiel) für jede geänderte Variante von Hand nachgezählt. Unveränderte, in Runde 1 bestandene Aussagen nicht erneut geprüft. Der Hinweis `bmr-zombuul-fool-bluff` erscheint bei jedem Zombuul, auch ohne Fool-Bluff (Lint-Bedingung `all: [zombuul]`). Das ist kein Befund.

### bmr-12-einsteiger – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Assassin-Text | generisch (vorher Beispiele, die nicht im Spiel sind) ✓ | [Assassin](https://wiki.bloodontheclocktower.com/Assassin) |

### bmr-12-pate – BESTANDEN MIT ANMERKUNGEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Befund R1 (Zombuul) | behoben ✓ | [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul) |
| Befund R1 (Godfather-Beispiel Tinker) | aufgelöst: Outsider jetzt Tinker (statt Goon). 8/1/2/1 ✓; Rationale „übrig bleibt nur der Tinker“ ✓; Goon-Reste entfernt ✓; Tinker-Hinweis korrekt ✓ | [Godfather](https://wiki.bloodontheclocktower.com/Godfather), [Tinker](https://wiki.bloodontheclocktower.com/Tinker) |
| Godfather-Satz neu | **Beispiel nennt eine Rolle, die nicht im Spiel ist** | siehe unten |

Anmerkung: „überlebt der Outsider (z. B. durch den Devil's Advocate), nicht.“ Minions hier sind Godfather und Mastermind; einen Devil's Advocate gibt es nicht. Das verstößt gegen `regeldetails.md` („Schutzbeispiele nur mit Rollen nennen, die im Spiel sind“). Im Spiel kann der **Pacifist** einen hingerichteten (guten) Tinker retten. Der Fool schützt nur sich selbst. [Pacifist](https://wiki.bloodontheclocktower.com/Pacifist)
**Korrektur:** „(z. B. durch den Devil's Advocate)“ → „(z. B. durch den Pacifist)“.

### bmr-12-wahnsinnige-nacht – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Befund R1 (Lunatic-Ziel in Nacht 1) | behoben: kein Ziel mehr (Shabaloth handelt erst ab Nacht 2) ✓ | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic), [Shabaloth](https://wiki.bloodontheclocktower.com/Shabaloth) |
| Befund R1 (Dämon-Info) | behoben ✓ | Lunatic |
| Befund R1 (Rationale „Gut sieht zwei Shabaloths“) | behoben: „hält sich ebenfalls für den Shabaloth; nur der echte tötet“ ✓ | Lunatic |
| Goon-Dauer, Assassin-Text | behoben ✓ | [Goon](https://wiki.bloodontheclocktower.com/Goon) |
