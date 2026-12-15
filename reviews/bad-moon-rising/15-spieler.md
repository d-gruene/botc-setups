# Prüfbericht Bad Moon Rising – 15 Spieler

## Balance-Kritik

Kennzahlen: einsteiger z=+0,41 / P37 · giftiger-mond z=+0,03 / P63 · schlachtfest z=−0,22 / P84.

### bmr-15-einsteiger „Der Pate lädt ein“ (Zombuul, Godfather −1, Devil's Advocate, Mastermind, Moonchild)
- **Böse optimal:** Der Devil's Advocate verhindert eine Hinrichtung, dann folgt ein todloser Tag und der Zombuul tötet. Der Godfather löst nur aus, wenn das Moonchild hingerichtet wird. Das geschieht höchstens einmal und reißt dann zusätzlich das Moonchild-Opfer mit. Mehr Tötungskraft hat Böse nicht.
- **Gut optimal:** Fünf Info-Rollen (Grandmother, Chambermaid, Gambler, Gossip, Courtier-Ziel); täglich hinrichten stoppt den Zombuul. Gut ist klar im Vorteil, für Einsteiger ist das in Ordnung.
- **Spielspaß:** Sailor, Pacifist, Fool und Devil's Advocate verhindern Tode (laut meiner Zählung greift damit die Hinweis-Regel `bmr-zombuul-stall`, min. 3). Bei 15 Spielern bis zum Finale sind 12 Tote nötig. Mit höchstens einem Tod pro Tag und einem pro Nacht, oft weniger, rechne ich mit 7–10 Tagen. Für eine große Einsteiger-Runde zu lang.
- Dasselbe strukturelle Problem wie bei 12-pate: Der Godfather (−1) mit nur einem Outsider ist fast funktionslos.
- **Urteil: OK MIT ANMERKUNGEN.** Pacifist → Exorcist (z +0,41 → +0,66, P37 unverändert; im Einsteiger-Profil). Das nimmt einen Todesverhinderer heraus und bringt eine Rolle, die den Zombuul direkt angreift. Bluffs dann: Innkeeper, Tea Lady, Pacifist.

### bmr-15-giftiger-mond „Giftiger Mond“ (Pukka, Devil's Advocate, Assassin, Mastermind, Goon, Moonchild)
- **Böse optimal:** Der Pukka vergiftet Info-Rollen (Chambermaid, Gambler), der Assassin räumt den Innkeeper ab, der Devil's Advocate rettet hingerichtete Minions. Wählt der Pukka den Goon, ist der Pukka betrunken und der Goon wird böse. Eine reizvolle Falle für Böse.
- **Gut optimal:** Ordentliche Info (Chambermaid, Gambler, Gossip), Innkeeper und Tea Lady gegen das langsame Pukka-Töten, der Professor als zweite Chance. Courtier ist nur Bluff, gegen Minions hat Gut also nur den Minstrel. Insgesamt passend ausgeglichen.
- **Abwechslung:** Dasselbe Minion-Trio wie bei 15-schlachtfest (Devil's Advocate, Assassin, Mastermind). Zwei der drei 15er-Varianten haben identische Minions.
- **Urteil: OK MIT ANMERKUNGEN.** Den Trio-Bruch empfehle ich in 15-schlachtfest (siehe unten), nicht hier. Gerechnete Alternativen: Godfather −1 (Goon → Grandmother, nur Moonchild) ergibt z=+0,54 / P37, wiederholt aber das „Godfather mit nur einem Outsider“-Problem von 12-pate und 15-einsteiger. Godfather +1 (Pacifist → Tinker) ergibt z=−0,97, außerhalb des Profils.

### bmr-15-schlachtfest „Schlachtfest“ (Shabaloth, Devil's Advocate, Assassin, Mastermind, Goon, Lunatic als Po)
- **Böse optimal:** Der Shabaloth tötet zwei, der Assassin einen; der Devil's Advocate und der Mastermind retten Böse. Rechnung: 15 → 14 → 11 → 10 → 8 → 7 → 5 → 4 → Finale um Tag 5. Böse bluffen Grandmother oder Professor, beides schwer zu widerlegen.
- **Gut optimal:** Viel Schutz (Sailor, Exorcist, Innkeeper, Tea Lady, Pacifist, Fool), Info nur von Chambermaid und Gambler, kein Courtier im Spiel. Gegen den Shabaloth fehlt der stärkste Konter, das ist Absicht für Experten. Ein Info-Mangel bei 15 Spielern ist aber hart.
- **Lunatic als Po neben echtem Shabaloth:** Der Lunatic tötet höchstens einmal (oder dreimal nach dem Aufladen), es sterben aber stets zwei. Der Shabaloth kann ein Lunatic-Ziel plus ein eigenes Ziel töten; der Lunatic hält das zweite für den Assassin. Das funktioniert eine Weile, nach einer Lade-Nacht ohne drei Tote aber nicht mehr. Das ist vertretbar, aber `lunatic_as: shabaloth` wäre überzeugender (z unverändert −0,22). Das wiederholt allerdings 12-wahnsinnige-nacht.
- **Urteil: OK MIT ANMERKUNGEN.** Bevorzugter Tausch für die Abwechslung: Mastermind → Godfather (+1), dabei Fool → Tinker und Pacifist → Courtier (z −0,22 → −0,59, P84; im Experten-Profil). Das bricht die doppelte Trio-Wiederholung bei 15, und Gut bekommt mit dem Courtier eine echte Antwort auf den Shabaloth. Die Bluffs müssen dann Courtier verlieren (z. B. Grandmother, Professor, Fool).

## Regelprüfung

Geprüft von `regel-pruefer` am 2026-12-15. Werkzeug: `python -m botc validate ../setups/bad-moon-rising -v` → 0 Fehler, 0 Warnungen; Hinweise `bmr-zombuul-stall`, `bmr-courtier-minstrel` (einsteiger). Nacht-1-Listen stimmen mit `python -m botc nightorder` überein.
Basisverteilung 15 Spieler: 9 Townsfolk / 2 Outsider / 3 Minions / 1 Dämon ([Setup](https://wiki.bloodontheclocktower.com/Setup)). 15 Spieler → 0 Traveller.

### bmr-15-einsteiger – Der Pate lädt ein

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok (2 Hinweise) | s. o. |
| Verteilung | Godfather −1 → 10/1/3/1; tatsächlich 10 TF, 1 OS (Moonchild), 3 M, 1 D (Zombuul) – passt; Zählangabe nachgezählt – korrekt | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller | 0 – korrekt | – |
| Nacht 1 | Minion-Info → Dämon-Info → Sailor → Courtier → Godfather → Devil's Advocate → Grandmother → Chambermaid – vollständig, korrekt | [Sailor](https://wiki.bloodontheclocktower.com/Sailor), [Courtier](https://wiki.bloodontheclocktower.com/Courtier) |
| Godfather | „z. B. Tinker“ – kein Tinker im Spiel; einziger Outsider ist das Moonchild. Ergänzbar: Ein vom Devil's Advocate geretteter Outsider löst keinen Godfather-Kill aus | Godfather |
| Zombuul | **ungenau**: „eine Hinrichtung zählt als Tod“. Mit Devil's Advocate, Pacifist und Fool überleben Hingerichtete oft; dann gab es keinen Tod und der Zombuul tötet. Gerade in einer Einsteigerrunde relevant | [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul), [Pacifist](https://wiki.bloodontheclocktower.com/Pacifist), [Fool](https://wiki.bloodontheclocktower.com/Fool), [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate) |
| Mastermind, Moonchild | korrekt | [Mastermind](https://wiki.bloodontheclocktower.com/Mastermind), [Moonchild](https://wiki.bloodontheclocktower.com/Moonchild) |
| Bluffs | Exorcist, Innkeeper, Tea Lady – gut, nicht im Spiel | – |

**Urteil: BESTANDEN MIT ANMERKUNGEN** – Zombuul-Satz präzisieren: „Zählt nur, wenn der Hingerichtete tatsächlich stirbt (nicht bei Rettung durch Devil's Advocate, Pacifist oder Fool).“ Beim Godfather „z. B. Tinker“ durch „hier: das Moonchild“ ersetzen.

### bmr-15-giftiger-mond – Giftiger Mond

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok | s. o. |
| Verteilung | kein Modifikator → 9 TF, 2 OS (Goon, Moonchild), 3 M, 1 D (Pukka) – passt | Setup |
| Traveller | 0 – korrekt | – |
| Nacht 1 | Minion-Info → Dämon-Info → Sailor → Devil's Advocate → Pukka → Chambermaid – vollständig, korrekt | [Pukka](https://wiki.bloodontheclocktower.com/Pukka) |
| Pukka | korrekt; Tipp (Goon, Innkeeper nachlesen) passend: Wählt der Pukka den Goon, ist er betrunken und das Gift wirkt nicht. Der Innkeeper verhindert den Pukka-Tod | Pukka, [Goon](https://wiki.bloodontheclocktower.com/Goon), [Innkeeper](https://wiki.bloodontheclocktower.com/Innkeeper) |
| Goon | korrekt (Dauer „bis zur Abenddämmerung“ fehlt). Assassin auf Goon: Goon stirbt und wird böse | Goon, [Assassin](https://wiki.bloodontheclocktower.com/Assassin) |
| Assassin, Devil's Advocate, Mastermind, Moonchild | korrekt | Wiki |
| Bluffs | Grandmother, Courtier, Fool (+ Exorcist) – gut, nicht im Spiel | – |

**Urteil: BESTANDEN** (optional: Goon-Dauer ergänzen).

### bmr-15-schlachtfest – Schlachtfest

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok | s. o. |
| Verteilung | 9 TF, 2 OS (Goon, Lunatic), 3 M, 1 D (Shabaloth) – passt; `lunatic_as: po` (anderer Dämon als der echte) zulässig | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |
| Traveller | 0 – korrekt | – |
| Nacht 1 – Reihenfolge | Minion-Info → Lunatic → Dämon-Info → Sailor → Devil's Advocate → Chambermaid – korrekt | Lunatic |
| Nacht 1 – Lunatic | **FEHLER**: „sein Angriffsziel merken“. Der Po handelt in Nacht 1 nicht, also wählt der Lunatic-„Po“ kein Ziel. Ein Wecken zur Zielwahl würde die Rolle verraten | Lunatic, [Po](https://wiki.bloodontheclocktower.com/Po) |
| Nacht 1 – Dämon-Info | unvollständig: Der Dämon sieht in Nacht 1 auch das Lunatic-Token und den Lunatic-Spieler | Lunatic |
| Shabaloth, Assassin, Devil's Advocate, Mastermind | korrekt | [Shabaloth](https://wiki.bloodontheclocktower.com/Shabaloth) |
| Bluffs | Grandmother, Courtier, Professor (+ Gossip) – gut, nicht im Spiel | – |

**Urteil: DURCHGEFALLEN** – Korrektur:
1. Nacht-1-Punkt Lunatic: „Lunatic - wie den Dämon (Po) wecken: beliebige Spieler als seine Minions zeigen, drei Bluffs zeigen. Kein Angriffsziel, weil der Po in Nacht 1 nicht handelt.“
2. Dämon-Info um „und den Lunatic (Token und Spieler)“ ergänzen.

### Vorschlag für regeldetails.md
(gilt für den ganzen Block 11–15)

1. **Korrektur des bestehenden Pukka-Eintrags:** „Exorcist auf dem Pukka: … kein Tod in dieser Nacht“ ist falsch. Laut Wiki stirbt der zuvor Vergiftete trotzdem. Der Pukka wacht nur nicht auf und vergiftet niemanden neu. [Pukka](https://wiki.bloodontheclocktower.com/Pukka), [Exorcist](https://wiki.bloodontheclocktower.com/Exorcist)
2. **Lunatic, Nacht 1:** Der Lunatic handelt wie der Dämon, für den er sich hält. Ist das ein Dämon ohne Nacht-1-Aktion (Po, Shabaloth, Zombuul), bekommt er nur „Minions“ und Bluffs gezeigt, aber kein Angriffsziel. Der echte Dämon sieht bei der Dämon-Info zusätzlich das Lunatic-Token und den Spieler. → Auch `night1_text` des Lunatic in `data/scripts/bad-moon-rising/script.yaml` korrigieren (er erzeugt den Fehler in allen vier Lunatic-Varianten). [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic)
3. **Zombuul präzisieren:** Nur ein tatsächlicher Tod zählt. Überlebt der Hingerichtete (Devil's Advocate, Pacifist, Fool, Tea Lady) oder wird ein bereits Toter hingerichtet, war der Tag ohne Tod. [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul)
4. **Tea Lady:** Ihr Schutz gilt auch gegen Hinrichtung (Spieler „hingerichtet, bleibt aber am Leben“). Nur der Assassin umgeht ihn. [Tea Lady](https://wiki.bloodontheclocktower.com/Tea_Lady)
5. **Godfather + Devil's Advocate:** Überlebt ein hingerichteter Outsider durch den Devil's Advocate, tötet der Godfather nicht. Beispiele im Godfather-Satz nur mit Outsidern nennen, die im Spiel sind. [Godfather](https://wiki.bloodontheclocktower.com/Godfather)
6. **Assassin + Goon:** Der Goon stirbt und wird böse. Ein betrunkener Assassin tötet ihn nicht, der Goon wird trotzdem böse. [Assassin](https://wiki.bloodontheclocktower.com/Assassin)
7. **Po:** Nacht 1 und eine Exorcist-Nacht zählen nicht als „niemand gewählt“. [Po](https://wiki.bloodontheclocktower.com/Po)

## Regelprüfung (Runde 2)

Geprüft: `python3 -m botc validate ../setups/bad-moon-rising -v` → 0 Fehler, 0 Warnungen (nur Hinweise); Diff `git diff 14971e1 HEAD -- setups/`; Nacht-1-Listen mit `python3 -m botc nightorder` verglichen (alle gleich); Verteilung und Bluffs (gut, nicht im Spiel) für jede geänderte Variante von Hand nachgezählt. Unveränderte, in Runde 1 bestandene Aussagen nicht erneut geprüft. Der Hinweis `bmr-zombuul-fool-bluff` erscheint bei jedem Zombuul, auch ohne Fool-Bluff (Lint-Bedingung `all: [zombuul]`). Das ist kein Befund.

### bmr-15-einsteiger – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Befund R1 (Zombuul) | behoben ✓ | [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul) |
| Befund R1 (Godfather „z. B. Tinker“) | behoben: Beispiel entfernt, Devil's-Advocate-Fall ergänzt, der Devil's Advocate ist im Spiel ✓ | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |

### bmr-15-giftiger-mond – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Goon-Dauer (R1 optional) | ergänzt ✓ | [Goon](https://wiki.bloodontheclocktower.com/Goon) |
| Assassin-Text | generisch ✓ | [Assassin](https://wiki.bloodontheclocktower.com/Assassin) |

### bmr-15-schlachtfest – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Befund R1 (Lunatic-Ziel in Nacht 1) | behoben: kein Ziel (`lunatic_as: po`) ✓ | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic), [Po](https://wiki.bloodontheclocktower.com/Po) |
| Befund R1 (Dämon-Info) | behoben ✓ | Lunatic |
| Verteilung neu | Basis 9/2/3/1, Godfather +1 → 8/3/3/1; tatsächlich 8 TF, 3 OS (Goon, Lunatic, Tinker), 3 M (Godfather, Devil's Advocate, Assassin), 1 D (Shabaloth) = 15 ✓; Zählangabe „8 Townsfolk, 3 Outsider“ ✓; 0 Traveller ✓ | [Godfather](https://wiki.bloodontheclocktower.com/Godfather), [Setup](https://wiki.bloodontheclocktower.com/Setup) |
| Nacht 1 neu | Minion-Info → Lunatic → Dämon-Info → Sailor → Courtier → Godfather → Devil's Advocate → Chambermaid, identisch mit `nightorder` ✓. Der Godfather sieht Goon, Lunatic und Tinker | Godfather |
| Godfather-Sätze | korrekt; der Devil's Advocate ist im Spiel ✓. Stirbt der Lunatic oder Tinker tagsüber, löst das ebenfalls aus | Godfather, [Tinker](https://wiki.bloodontheclocktower.com/Tinker) |
| Mastermind-Reste | nur noch im „Überarbeitet“-Vermerk ✓ | – |
| Bluffs neu | grandmother, professor, fool + pacifist – gut, nicht im Spiel ✓ (Shabaloth, Fool-Bluff zulässig) | – |

Optional: einen Tinker-Hinweis in `watch_out` aufnehmen („kann jederzeit sterben“) und Tinker im Tipp zur Buchführung ergänzen.

### Vorschlag für regeldetails.md (Runde 2)

- **Textbausteine an das Setup anpassen:** Der neue Godfather-Baustein „(z. B. durch den Devil's Advocate)“ wurde auch in Varianten ohne Devil's Advocate übernommen (bmr-12-pate, bmr-13-der-schlafende; in BMR 06–10 auch bmr-07-patenonkel, bmr-08-almanach, bmr-10-paten-und-patienten). Das Rettungsbeispiel muss eine Rolle nennen, die im Spiel ist: Devil's Advocate, Pacifist (nur gute Outsider) oder Tea Lady (Nachbarn gut). Gibt es keine, fällt die Klammer weg. Ein Lint `godfather-da-example` (Text enthält „Devil's Advocate“, Rolle fehlt) würde das abfangen. [Godfather](https://wiki.bloodontheclocktower.com/Godfather)
