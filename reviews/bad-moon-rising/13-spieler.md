# Prüfbericht Bad Moon Rising – 13 Spieler

## Balance-Kritik

Kennzahlen: einsteiger z=+0,05 / P54 · gift-und-gewalt z=−0,49 / P54 · der-schlafende z=−0,31 / P82.

### bmr-13-einsteiger „Volles Wirtshaus“ (Po, Devil's Advocate, Assassin, Mastermind, 0 Outsider)
- **Böse optimal:** Drei Minions, die alle an Hinrichtungs- und Todesregeln drehen: Der Devil's Advocate rettet, der Assassin durchbricht Schutz, der Mastermind verlängert. Dazu der Po mit Lade-Nacht und Dreifach-Kill. Böse kann den Innkeeper per Assassin entfernen und dann aufladen.
- **Gut optimal:** Starke Info (Grandmother, Chambermaid, Gambler, Gossip), Courtier und Minstrel. Gut findet den Po realistisch über Chambermaid-Zählungen (der Po wacht auch in Ladenächten) und die Grandmother-Bestätigungen. Gut ist gut versorgt.
- **Schwierigkeitsgrad:** Komplexität P54 ist für 'einsteiger' die höchste im Block (die anderen liegen bei P21–37). Grund sind die drei Regelbrecher-Minions plus Po. Neulinge erleben ein „überlebt die Hinrichtung“, ein „Dämon tot, aber kein Sieg“ und einen Dreifach-Kill, alles in einem Spiel.
- Ohne Outsider spielt die Moonchild/Tinker-Lernkurve keine Rolle. Das ist positiv für Einsteiger.
- **Urteil: OK MIT ANMERKUNGEN.** Den naheliegenden Tausch Mastermind → Godfather (+1, Fool → Tinker) habe ich gerechnet: z=−1,03, außerhalb des Einsteiger-Profils. Mit Moonchild statt Tinker löst er `bmr-death-chain` aus (z=−1,74). Beides nicht empfohlen. Ich empfehle, das Setup so zu lassen, aber in den Storyteller-Tipps ausdrücklich zu erklären, wie man den Mastermind-Zusatztag verkündet.

### bmr-13-gift-und-gewalt „Gift und Gewalt“ (Pukka, Godfather +1, Devil's Advocate, Assassin, Tinker)
- **Böse optimal:** Der Pukka vergiftet die Chambermaid; ihre Info ist falsch, danach stirbt sie. Der Assassin tötet den Innkeeper. Die Godfather-Kills hängen am Tinker, dessen Tod der Storyteller bestimmt. Der Storyteller entscheidet damit faktisch, wann der Godfather tötet (Königsmacher-Hebel, das sollten die Notizen erwähnen).
- **Gut optimal:** Fünf Schutzrollen (Sailor, Exorcist, Innkeeper, Tea Lady, Fool), aber nur eine echte Info-Rolle (Chambermaid). Das Spiel wird zäh und informationsarm: Wenige sterben, aber niemand weiß, wer der Dämon ist. Gut erkennt den Pukka nur an Exorcist-Nächten ohne Tod.
- Für 'fortgeschritten' zu viel Schutz und zu wenig Info. Der Fool bringt bei einem Dämon, der nur einmal pro Nacht verzögert tötet, fast nichts.
- **Urteil: OK MIT ANMERKUNGEN.** Fool → Grandmother (z −0,49 → −0,49; die Heuristik bewertet beide Rollen gleich). Gut bekommt damit eine zweite feste Spur ab Nacht 1, und gegen den Pukka spielt Info eine größere Rolle als Schutz. Die Bluffs (Gambler, Courtier, Pacifist) bleiben gültig.

### bmr-13-der-schlafende „Der Schlafende“ (Zombuul, Godfather +1, Assassin, Mastermind, Goon)
- **Böse optimal:** Der Zombuul tötet nur nach todlosen Tagen, der Godfather nur nach einem Goon-Tod am Tag, der Assassin einmal. Böse gewinnt nicht durch Kills, sondern dadurch, dass Gut sich durch Hinrichtungen guter Spieler selbst dezimiert und der Zombuul zweimal sterben muss.
- **Gut optimal:** Täglich hinrichten. Innkeeper und Tea Lady sind gegen einen Zombuul, der fast nie tötet, nahezu wirkungslos. Der Exorcist blockt den Zombuul in seinen seltenen Kill-Nächten. Gambler und Gossip sind die einzigen Info-Quellen, und beide gefährden sich selbst.
- **Spielspaß:** 13 Spieler und ein Dämon, der praktisch nie tötet: Das Spiel kann 8+ Tage dauern. Das ist ein bewusster „Abnutzungskampf“, aber für eine große Runde zäh. Am Ende des Spiels stellen Zombuul-Schein-Tod und Mastermind wieder doppelt die Frage, ob das Spiel schon vorbei ist.
- **Urteil: OK MIT ANMERKUNGEN.** Innkeeper → Chambermaid (z −0,31 → −0,67, P82 bleibt; im Experten-Profil). Schutz ist hier totes Gewicht. Die Chambermaid erkennt den Zombuul, weil er nur in Kill-Nächten wacht, und liefert Gut die fehlende Spur. Die Chambermaid steht bisher nur als Bluff-Alternative und wäre dann zu streichen.

## Regelprüfung

Geprüft von `regel-pruefer` am 2026-12-15. Werkzeug: `python -m botc validate ../setups/bad-moon-rising -v` → 0 Fehler, 0 Warnungen; Hinweis `bmr-courtier-minstrel` (einsteiger, der-schlafende). Nacht-1-Listen stimmen mit `python -m botc nightorder` überein.
Basisverteilung 13 Spieler: 9 Townsfolk / 0 Outsider / 3 Minions / 1 Dämon ([Setup](https://wiki.bloodontheclocktower.com/Setup)). Mit Godfather bei 0 Basis-Outsidern ist nur +1 möglich → 8/1/3/1. Keine Traveller.

### bmr-13-einsteiger – Volles Wirtshaus

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok (1 Hinweis) | s. o. |
| Verteilung | kein Modifikator → 9 TF, 0 OS, 3 M, 1 D (Po) – passt | Setup |
| Traveller | 0 – korrekt | – |
| Nacht 1 | Minion-Info → Dämon-Info → Sailor → Courtier → Devil's Advocate → Grandmother → Chambermaid – vollständig, korrekt; Innkeeper, Gambler, Gossip, Assassin, Po wachen nicht | [Innkeeper](https://wiki.bloodontheclocktower.com/Innkeeper), [Gambler](https://wiki.bloodontheclocktower.com/Gambler), [Gossip](https://wiki.bloodontheclocktower.com/Gossip) |
| Innkeeper | korrekt (zwei Spieler geschützt, einer betrunken bis Abenddämmerung; der Storyteller wählt, wer) | Innkeeper |
| Po, Devil's Advocate, Assassin, Mastermind | korrekt | [Po](https://wiki.bloodontheclocktower.com/Po), [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate), [Assassin](https://wiki.bloodontheclocktower.com/Assassin), [Mastermind](https://wiki.bloodontheclocktower.com/Mastermind) |
| Bluffs | Professor, Tea Lady, Pacifist (+ Exorcist) – gut, nicht im Spiel; „Tea Lady … erklärt überlebte Angriffe“ korrekt (schützt auch vor Hinrichtung) | [Tea Lady](https://wiki.bloodontheclocktower.com/Tea_Lady) |

**Urteil: BESTANDEN**

### bmr-13-gift-und-gewalt – Gift und Gewalt

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok | s. o. |
| Verteilung | Godfather +1 → 8/1/3/1; tatsächlich 8 TF, 1 OS (Tinker), 3 M, 1 D (Pukka) – passt; Zählangabe korrekt | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller | 0 – korrekt | – |
| Nacht 1 | Minion-Info → Dämon-Info → Sailor → Godfather → Devil's Advocate → Pukka → Chambermaid – vollständig, korrekt | [Pukka](https://wiki.bloodontheclocktower.com/Pukka) |
| Godfather | korrekt; Tinker-Beispiel passt hier. Ergänzbar: Rettet der Devil's Advocate einen hingerichteten Outsider, tötet der Godfather nicht (Wiki-Beispiel) | Godfather |
| Pukka | korrekt; Tipp „Pukka-Interaktionen vorher nachlesen“ behauptet nichts Falsches. Achtung: Wählt der Exorcist den Pukka, stirbt der zuvor Vergiftete **trotzdem**. Der Pukka vergiftet dann nur niemanden neu | Pukka, [Exorcist](https://wiki.bloodontheclocktower.com/Exorcist) |
| Assassin, Devil's Advocate, Sailor | korrekt | Wiki |
| Bluffs | Gambler, Courtier, Pacifist (+ Grandmother) – gut, nicht im Spiel | – |

**Urteil: BESTANDEN** (optional: Godfather/Devil's-Advocate-Hinweis ergänzen).

### bmr-13-der-schlafende – Der Schlafende

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok (1 Hinweis) | s. o. |
| Verteilung | Godfather +1 → 8 TF, 1 OS (Goon), 3 M, 1 D (Zombuul) – passt; Zählangabe korrekt | Godfather |
| Traveller | 0 – korrekt | – |
| Nacht 1 | Minion-Info → Dämon-Info → Courtier → Godfather – vollständig, korrekt | [Courtier](https://wiki.bloodontheclocktower.com/Courtier) |
| Godfather | „z. B. Tinker“ – kein Tinker im Spiel; einziger Outsider ist der Goon | Godfather |
| Zombuul | **ungenau**: „eine Hinrichtung zählt als Tod“. Ein Hingerichteter neben guter Tea Lady überlebt; dann gab es keinen Tod und der Zombuul tötet | [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul), Tea Lady |
| Rationale | „muss zweimal sterben“ – korrekt | Zombuul |
| Mastermind, Goon | korrekt (Goon: Dauer fehlt). Ergänzbar: Greift der Assassin den Goon an, stirbt dieser und wird böse | [Goon](https://wiki.bloodontheclocktower.com/Goon), Assassin |
| Bluffs | Sailor, Fool, Pacifist (+ Chambermaid) – gut, nicht im Spiel | – |

**Urteil: BESTANDEN MIT ANMERKUNGEN** – Zombuul-Satz präzisieren: „Zählt nur, wenn tatsächlich jemand gestorben ist.“ Beim Godfather das Beispiel „z. B. Tinker“ durch „hier: der Goon“ ersetzen.

## Regelprüfung (Runde 2)

Geprüft: `python3 -m botc validate ../setups/bad-moon-rising -v` → 0 Fehler, 0 Warnungen (nur Hinweise); Diff `git diff 14971e1 HEAD -- setups/`; Nacht-1-Listen mit `python3 -m botc nightorder` verglichen (alle gleich); Verteilung und Bluffs (gut, nicht im Spiel) für jede geänderte Variante von Hand nachgezählt. Unveränderte, in Runde 1 bestandene Aussagen nicht erneut geprüft. Der Hinweis `bmr-zombuul-fool-bluff` erscheint bei jedem Zombuul, auch ohne Fool-Bluff (Lint-Bedingung `all: [zombuul]`). Das ist kein Befund.

### bmr-13-einsteiger – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Assassin-Text | generisch ✓ | [Assassin](https://wiki.bloodontheclocktower.com/Assassin) |

### bmr-13-gift-und-gewalt – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Fool → Grandmother | 8/1/3/1 ✓ (Godfather +1); Grandmother in Nacht 1 nach Pukka, vor Chambermaid ✓ | [Grandmother](https://wiki.bloodontheclocktower.com/Grandmother) |
| Godfather-Satz (R1 optional) | ergänzt; Devil's Advocate ist hier im Spiel ✓ | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Bluffs neu | gambler, courtier, pacifist + fool – gut, nicht im Spiel ✓ (Dämon Pukka, Fool-Bluff zulässig) | – |
| Rationale | Schutzrollen-Aufzählung ohne Fool ✓; „Überarbeitet“-Vermerk sachlich ✓ | – |

### bmr-13-der-schlafende – BESTANDEN MIT ANMERKUNGEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Befund R1 (Zombuul) | behoben ✓ | [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul) |
| Befund R1 (Godfather „z. B. Tinker“) | behoben, aber neues Beispiel nicht im Spiel | siehe unten |
| Innkeeper → Chambermaid | 8/1/3/1 ✓; Chambermaid in Nacht 1 nach Godfather ✓ | [Chambermaid](https://wiki.bloodontheclocktower.com/Chambermaid) |
| Goon-Dauer | behoben ✓ | [Goon](https://wiki.bloodontheclocktower.com/Goon) |
| Bluffs neu | sailor, innkeeper, pacifist + grandmother – gut, nicht im Spiel ✓; „Kein Fool-Bluff“ korrekt ✓ | – |

Anmerkung: „überlebt der Outsider (z. B. durch den Devil's Advocate), nicht.“ Minions hier sind Godfather, Assassin und Mastermind; einen Devil's Advocate gibt es nicht. Im Spiel kann nur die **Tea Lady** einen hingerichteten Goon retten, und das nur, wenn beide lebenden Nachbarn gut sind. [Tea Lady](https://wiki.bloodontheclocktower.com/Tea_Lady)
**Korrektur:** „(z. B. durch den Devil's Advocate)“ → „(z. B. durch die Tea Lady)“.
