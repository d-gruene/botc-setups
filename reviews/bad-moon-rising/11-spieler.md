# Prüfbericht Bad Moon Rising – 11 Spieler

## Balance-Kritik

Kennzahlen (`python -m botc score`): einsteiger z=+0,40 / P21 · doppelschlag z=−0,04 / P47 · giftmischer z=−0,33 / P73.

### bmr-11-einsteiger „Der lange Atem“ (Zombuul, Devil's Advocate, Mastermind, Moonchild)
- **Böse optimal:** Der Zombuul tötet nur nach Tagen ohne Tod. Der Devil's Advocate schützt den Spieler, der hingerichtet werden soll; so entsteht ein todloser Tag und der Zombuul darf töten. Böse spielt also auf „Hinrichtung verhindern“. Fool und Sailor als Bluffs erklären Nächte ohne Tod, aber kaum eine Rettung vor der Hinrichtung. Als Bluff bräuchte Böse eher den Pacifist; der steht nur bei den Alternativen.
- **Gut optimal:** Jeden Tag hinrichten, dann tötet der Zombuul praktisch nie. Grandmother und Chambermaid liefern verlässliche Infos, Gossip Druck. Der Courtier auf den Devil's Advocate legt die Hinrichtungsbremse für drei Tage lahm. Bei 11 Spielern reicht das für etwa 7–8 Hinrichtungen, mehr als genug für zwei Zombuul-Tode.
- Die Tötungskraft ist sehr niedrig (höchstens ein Tod pro Nacht, oft keiner), Selbstgefährdung entsteht nur durch Gossip und Moonchild. Eher gut-lastig, also passend für Einsteiger.
- **Regelfalle für Neulinge:** Zwei Mechaniken lassen das Spiel nach einem scheinbaren Sieg weiterlaufen: der Schein-Tod des Zombuul und der Zusatztag des Mastermind. Neulinge können am Ende nicht unterscheiden, ob gerade der Zombuul nur scheinbar gestorben ist oder der Mastermind einen Tag erzwingt. Das sollten die Storyteller-Notizen ausdrücklich ansprechen.
- Tea Lady ist gegen einen Zombuul, der kaum tötet, fast wirkungslos.
- **Urteil: OK MIT ANMERKUNGEN.** Optional Mastermind → Assassin: z bleibt +0,40, die Komplexität sinkt auf P6, und die Doppeldeutigkeit beim Spielende fällt weg. Tea Lady → Gambler wäre eine weitere Info, ist aber nicht nötig.

### bmr-11-doppelschlag „Doppelschlag“ (Shabaloth, Assassin, Mastermind, Goon)
- **Böse optimal:** In Nacht 2 tötet der Assassin den Innkeeper oder Exorcist, der Shabaloth zwei weitere. Rechnung: 11 → Hinrichtung Tag 1 → 10 → Nacht 2 bis zu −3 → 7 → Tag 2 → 6 → Nacht 3 −2 → 4 → Tag 3 → 3. Ohne Schutztreffer steht das Finale schon am Tag 3–4. Der Mastermind ist die Versicherung für einen Fehlgriff am Finaltag.
- **Gut optimal:** Echte Information liefert nur die Chambermaid. Der Exorcist bekommt keine Info, nur den Dämon-Block. Tea Lady, Innkeeper und Fool verlangsamen das Sterben, zeigen aber nicht auf den Dämon. Gut muss den Shabaloth über das Todesmuster und Exorcist-Nächte ohne Tod einkreisen. Mit 11 Spielern bleiben dafür etwa drei Tage.
- Gut fehlt Information, Schutz hat es genug. z=−0,04 unterschätzt meiner Meinung nach den Druck auf Gut: Der Fool (Schutz 1) zählt so viel wie eine Grandmother, obwohl er bei zwei Kills pro Nacht kaum ins Gewicht fällt.
- Der Goon ist hier ein starker Zufallsfaktor: Wählt der Shabaloth ihn, ist der Shabaloth eine Nacht betrunken. Gut.
- **Urteil: OK MIT ANMERKUNGEN.** Fool → Grandmother (z −0,04 → −0,04, P47 unverändert; die Heuristik sieht keinen Unterschied). Gut hätte dann ab Nacht 1 eine zweite verlässliche Spur. Die Bluffs (Sailor, Gambler, Courtier) bleiben gültig.

### bmr-11-giftmischer „Gift und Wahn“ (Pukka, Assassin, Devil's Advocate, Lunatic als Po)
- **Böse optimal:** Der Pukka vergiftet Gambler oder Chambermaid (die Info ist falsch, danach stirbt das Ziel), der Assassin räumt einmalig den Innkeeper ab, der Devil's Advocate rettet hingerichtete Minions. Der Lunatic zieht Verdacht auf sich und belastet mit seinen „Minions“ Unschuldige.
- **Gut optimal:** Gambler, Gossip und Chambermaid sammeln Info. Der Exorcist auf dem Pukka ergibt eine Nacht ohne Tod und ohne neues Gift, ein starkes Signal. Mit nur einem verzögerten Tod pro Nacht (+1 Assassin) ist der Druck moderat. Gambler und Gossip gefährden sich zusätzlich selbst.
- **Lunatic als Po neben einem echten Pukka:** Der Lunatic „lädt auf“ oder tötet einmal, beim nächsten Mal dreimal. Der echte Pukka kann das nicht nachahmen (ein Tod, eine Nacht verzögert). Der Lunatic merkt deshalb spätestens ab Nacht 3, dass seine Kills nicht wirken. Die Fehlinformation verpufft schnell. `lunatic_as: pukka` wäre stimmiger: Der Pukka kennt die Ziele des Lunatic und kann eines davon vergiften, dann stirbt es wie erwartet. z unverändert −0,33.
- Pukka + Lunatic ist die verwaltungsintensivste Kombination im Skript (Hinweis `bmr-lunatic-pukka`) und für Experten okay. Allerdings fehlen Courtier und Minstrel, die einzigen Werkzeuge gegen Minions. Das ist der einzige Beutel im ganzen Block ohne Minstrel; ich halte das für gute Abwechslung.
- **Urteil: OK MIT ANMERKUNGEN.** `lunatic_as: po` → `pukka` (z −0,33, P73 unverändert).

## Regelprüfung

Geprüft von `regel-pruefer` am 2026-12-15. Werkzeug: `python -m botc validate ../setups/bad-moon-rising -v` → 0 Fehler, 0 Warnungen; Hinweise: `bmr-courtier-minstrel` (einsteiger), `bmr-lunatic-pukka` (giftmischer). Nacht-1-Listen stimmen mit `python -m botc nightorder` überein.
Basisverteilung 11 Spieler: 7 Townsfolk / 1 Outsider / 2 Minions / 1 Dämon ([Setup](https://wiki.bloodontheclocktower.com/Setup)). Keine Traveller.

### bmr-11-einsteiger – Der lange Atem

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok (1 Hinweis) | s. o. |
| Verteilung | kein Modifikator → 7/1/2/1; tatsächlich 7 TF, 1 OS (Moonchild), 2 M, 1 D (Zombuul) – passt | Setup |
| Traveller | 0 – korrekt | – |
| Nacht 1 | Minion-Info → Dämon-Info → Courtier → Devil's Advocate → Grandmother → Chambermaid – vollständig, Reihenfolge korrekt; Zombuul, Mastermind, Gossip, Professor, Minstrel, Tea Lady, Moonchild wachen nicht | [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul), [Courtier](https://wiki.bloodontheclocktower.com/Courtier), [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate) |
| Bluffs | Fool, Gambler, Sailor (+ Pacifist) – gut, nicht im Spiel | – |
| Zombuul | **ungenau**: „eine Hinrichtung zählt als Tod“. Zählt nur, wenn tatsächlich jemand stirbt. Überlebt der Hingerichtete (Devil's Advocate, Tea Lady – beide hier im Spiel) oder wird ein Toter hingerichtet, ist der Tag ohne Tod und der Zombuul tötet | [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul), [Tea Lady](https://wiki.bloodontheclocktower.com/Tea_Lady) |
| Mastermind, Moonchild, Minstrel, Devil's Advocate, Courtier, Grandmother, Chambermaid | korrekt wiedergegeben | jeweilige Wiki-Seite |
| Quittierte Warnungen | keine | – |

**Urteil: BESTANDEN MIT ANMERKUNGEN** – Zombuul-Satz ersetzen durch: „Der Zombuul tötet nur nach einem Tag, an dem niemand gestorben ist. Eine Hinrichtung zählt nur, wenn der Hingerichtete tatsächlich stirbt (nicht bei Rettung durch Devil's Advocate oder Tea Lady).“

### bmr-11-doppelschlag – Doppelschlag

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok | s. o. |
| Verteilung | 7 TF (inkl. Fool), 1 OS (Goon), 2 M, 1 D (Shabaloth) – passt | Setup |
| Traveller | 0 – korrekt | – |
| Nacht 1 | Minion-Info → Dämon-Info → Chambermaid – vollständig; Shabaloth, Assassin, Exorcist, Innkeeper, Professor wachen in Nacht 1 nicht | [Shabaloth](https://wiki.bloodontheclocktower.com/Shabaloth), [Assassin](https://wiki.bloodontheclocktower.com/Assassin), [Exorcist](https://wiki.bloodontheclocktower.com/Exorcist), [Innkeeper](https://wiki.bloodontheclocktower.com/Innkeeper), [Professor](https://wiki.bloodontheclocktower.com/Professor) |
| Bluffs | Sailor, Gambler, Courtier (+ Pacifist) – gut, nicht im Spiel | – |
| Shabaloth | korrekt; Wiederkäuen entscheidet der Storyteller – Tipp regelkonform | Shabaloth |
| Assassin | korrekt, Fool ausdrücklich umgangen (Wiki-Beispiel). Liste nennt Sailor (nur Bluff) – unschädlich | Assassin |
| Goon | inhaltlich korrekt, aber „betrunken“ ohne Dauer: richtig ist „bis zur Abenddämmerung“. Ergänzbar: Greift der Assassin den Goon an, stirbt er und wird böse | [Goon](https://wiki.bloodontheclocktower.com/Goon), Assassin |
| Exorcist, Mastermind | korrekt | Wiki |

**Urteil: BESTANDEN MIT ANMERKUNGEN** – Goon-Satz um „bis zur Abenddämmerung“ ergänzen.

### bmr-11-giftmischer – Gift und Wahn

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok (Hinweis Lunatic+Pukka) | s. o. |
| Verteilung | 7 TF, 1 OS (Lunatic), 2 M, 1 D (Pukka) – passt; `lunatic_as: po` gesetzt. Ein anderer Dämon als der echte ist erlaubt (zwei Dämon-Tokens in den Beutel) | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |
| Traveller | 0 – korrekt | – |
| Nacht 1 – Reihenfolge | Minion-Info → Lunatic → Dämon-Info → Devil's Advocate → Pukka → Chambermaid – korrekt | Lunatic |
| Nacht 1 – Lunatic | **FEHLER**: „sein Angriffsziel merken“. Der Lunatic handelt jede Nacht wie der Dämon, für den er sich hält. Der Po handelt in Nacht 1 nicht, also wählt der Lunatic-„Po“ kein Ziel. Lässt der Storyteller ihn wählen, verrät das dem Spieler, dass er nicht der Po ist | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic), [Po](https://wiki.bloodontheclocktower.com/Po) |
| Nacht 1 – Dämon-Info | unvollständig: Der echte Dämon sieht in Nacht 1 zusätzlich das Lunatic-Token und den Lunatic-Spieler | Lunatic |
| Pukka | korrekt (Nacht 1 vergiften, niemand stirbt; Tod in der Folgenacht) | [Pukka](https://wiki.bloodontheclocktower.com/Pukka) |
| Assassin, Devil's Advocate, Exorcist | korrekt | Wiki |
| Bluffs | Sailor, Tea Lady, Courtier (+ Pacifist) – gut, nicht im Spiel | – |

**Urteil: DURCHGEFALLEN** – Korrektur:
1. Nacht-1-Punkt Lunatic: „Lunatic - wie den Dämon (Po) wecken: beliebige Spieler als seine Minions zeigen, drei Bluffs zeigen. Kein Angriffsziel, weil der Po in Nacht 1 nicht handelt.“
2. Dämon-Info: „… seine Minions, drei Bluffs und den Lunatic (Token und Spieler).“

Vorschläge für regeldetails.md: gesammelt in `reviews/bad-moon-rising/15-spieler.md`.

## Regelprüfung (Runde 2)

Geprüft: `python3 -m botc validate ../setups/bad-moon-rising -v` → 0 Fehler, 0 Warnungen (nur Hinweise); Diff `git diff 14971e1 HEAD -- setups/`; Nacht-1-Listen mit `python3 -m botc nightorder` verglichen (alle gleich); Verteilung und Bluffs (gut, nicht im Spiel) für jede geänderte Variante von Hand nachgezählt. Unveränderte, in Runde 1 bestandene Aussagen nicht erneut geprüft. Der Hinweis `bmr-zombuul-fool-bluff` erscheint bei jedem Zombuul, auch ohne Fool-Bluff (Lint-Bedingung `all: [zombuul]`). Das ist kein Befund.

### bmr-11-einsteiger – BESTANDEN MIT ANMERKUNGEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Befund R1 (Zombuul) | behoben: „nur ein tatsächlicher Tod zählt – überlebt ein Hingerichteter, darf er töten“ ✓ | [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul) |
| Mastermind → Assassin | 7/1/2/1 ✓; Assassin ab Nacht 2, nicht in first_night ✓; Mastermind-Reste entfernt ✓ | [Assassin](https://wiki.bloodontheclocktower.com/Assassin) |
| Bluffs neu | gambler, sailor, pacifist + innkeeper – gut, nicht im Spiel ✓; „Kein Fool-Bluff“ korrekt begründet ✓ | Zombuul |
| Rationale | ungenau: „Der Devil's Advocate rettet Böse vor der Hinrichtung“ | siehe unten |

Anmerkung: Der Devil's Advocate wählt einen **beliebigen** lebenden Spieler, nicht nur böse. Das ist derselbe Befund wie in BMR 10 (Runde 2). **Korrektur:** „Der Devil's Advocate bewahrt einen gewählten Spieler – meist einen bösen – vor dem Hinrichtungstod“. [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate)

### bmr-11-doppelschlag – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Befund R1 (Goon-Dauer) | behoben ✓ | [Goon](https://wiki.bloodontheclocktower.com/Goon) |
| Fool → Grandmother | 7/1/2/1 ✓; Grandmother in Nacht 1 vor Chambermaid ✓ | [Grandmother](https://wiki.bloodontheclocktower.com/Grandmother) |
| Assassin-Text | generisch, keine Rollen mehr genannt, die nicht im Spiel sind ✓ | Assassin |
| Bluffs neu | sailor, gambler, fool + courtier – gut, nicht im Spiel ✓ (Dämon Shabaloth, Fool-Bluff zulässig) | – |

### bmr-11-giftmischer – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Befund R1 (Lunatic-Ziel in Nacht 1) | anders gelöst: `lunatic_as` von po auf **pukka** geändert. Damit ist die Wahl in Nacht 1 richtig („Als Schein-Pukka einen Spieler wählen lassen … keine Wirkung“) ✓ | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic), [Pukka](https://wiki.bloodontheclocktower.com/Pukka) |
| Befund R1 (Dämon-Info) | behoben: Lunatic-Token und -Spieler, danach das Lunatic-Ziel ✓ | Lunatic |
| Rationale | „hält sich ebenfalls für den Pukka“ passt zu `lunatic_as` ✓ | – |
