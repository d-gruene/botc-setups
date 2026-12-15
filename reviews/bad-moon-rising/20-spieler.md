# Prüfbericht Bad Moon Rising – 20 Spieler

## Regelprüfung

`python3 -m botc validate`: 0 Fehler, 0 Warnungen; nur Hinweise (bmr-zombuul-stall, bmr-courtier-minstrel, bmr-zombuul-fool-bluff, bmr-lunatic-pukka) – keine Quittierung nötig. Kein Fool-Bluff bei Zombuul-Varianten. Verteilung, Bluffs und Nacht-1-Liste unabhängig nachgerechnet.

### bmr-20-einsteiger

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Basis 15: 9/2/3/1. kein Modifikator → Soll 9/2/3/1, Ist 9/2/3/1 ✓ | [Setup](https://wiki.bloodontheclocktower.com/Setup), [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller-Anzahl / Gesinnung | 20 − 15 = 5 ✓. 5 Traveller, `evil_max: 0`. Anmerkung: Wiki empfiehlt bei 3–5 Travellern „einen, manchmal zwei“ böse, bei wenigen meist gut. Für Einsteiger vertretbar, aber in `notes` als bewusste Abweichung kennzeichnen. | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Traveller-Pool | Anmerkung: Bei 5 Travellern und 5 BMR-Travellern sind Bishop und Voudon zwangsläufig dabei; „zuerst Apprentice, Matron oder Judge anbieten“ greift nur für drei. Ehrlich benennen. | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Bluffs | Fool, Sailor, Gambler; Alt. Exorcist: alle gut, nicht im Spiel, kein Drunk/Lunatic ✓ | Charakterliste der Variante |
| Nacht 1 | deckt sich mit `python -m botc nightorder` | Werkzeug |
| Po | korrekt: ab Nacht 2; nach „niemand“ drei Ziele | [Po](https://wiki.bloodontheclocktower.com/Po) |
| Goon | korrekt | [Goon](https://wiki.bloodontheclocktower.com/Goon) |
| Minion-/Dämon-Info, Mastermind, Assassin, Devil's Advocate | korrekt (DA: lebender Spieler, nicht derselbe wie letzte Nacht; wacht auch in Nacht 1) | [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate), regeldetails.md |
| Exil | korrekt: ≥ Hälfte aller Spieler inkl. Tote, Fähigkeiten wirken nicht | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice-Hinweis | Anmerkung: „wacht in Nacht 1 auf“ ist ungenau – er wacht in der **ersten Nacht nach seinem Eintritt** (Traveller können später einsteigen). Text auf „in seiner ersten Nacht“ ändern. | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |

**Urteil: BESTANDEN MIT ANMERKUNGEN**

- Traveller-notes: Bishop/Voudon bei 5 Travellern unvermeidbar, 0 böse bei 5 Travellern als bewusste Abweichung vom Wiki-Richtwert begründen; Apprentice-Formulierung.

### bmr-20-mondfinsternis

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Basis 15: 9/2/3/1. kein Modifikator → Soll 9/2/3/1, Ist 9/2/3/1 ✓ | [Setup](https://wiki.bloodontheclocktower.com/Setup), [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller-Anzahl / Gesinnung | 20 − 15 = 5 ✓. 5 Traveller, `evil_max: 1` als Richtwert – deckt sich mit Wiki („einer, manchmal zwei“); kein harter Deckel | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Bluffs | Professor, Courtier, Grandmother; Alt. Exorcist: alle gut, nicht im Spiel, kein Drunk/Lunatic ✓ | Charakterliste der Variante |
| Nacht 1 | deckt sich mit `python -m botc nightorder` | Werkzeug |
| Lunatic | korrekt: Minions-Hinweis auf so viele beliebige Spieler wie Minions, 3 Bluffs (dürfen im Spiel sein); Dämon sieht Lunatic-Token und dessen Ziele; Ziele ohne Wirkung. Abweichender Dämon (`lunatic_as`) ist laut Wiki erlaubt. | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |
| Zombuul | korrekt (Kill nur nach Tag ohne Tod, Scheintod). Optional ergänzen: Devil's Advocate kann den als tot registrierenden Zombuul nicht wählen. | [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul), [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate) |
| Minion-/Dämon-Info, Mastermind, Assassin, Devil's Advocate | korrekt (DA: lebender Spieler, nicht derselbe wie letzte Nacht; wacht auch in Nacht 1) | [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate), regeldetails.md |
| Exil | korrekt: ≥ Hälfte aller Spieler inkl. Tote, Fähigkeiten wirken nicht | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Traveller-Pool „empfohlen“ | Anmerkung: Die Wiki-Seite nennt Apprentice, Matron, Judge, Bishop, Voudon nur als **BMR-Traveller**, eine Empfehlungsliste gibt es dort nur für TB. „Alle fünf empfohlenen Traveller“ → „Alle fünf Traveller aus Bad Moon Rising“. | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice-Hinweis | Anmerkung: „wacht in Nacht 1 auf“ ist ungenau – er wacht in der **ersten Nacht nach seinem Eintritt** (Traveller können später einsteigen). Text auf „in seiner ersten Nacht“ ändern. | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |

**Urteil: BESTANDEN MIT ANMERKUNGEN**

- „empfohlenen“ umformulieren; Apprentice-Formulierung.

### bmr-20-der-letzte-akt

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Basis 15: 9/2/3/1. Godfather +1 Outsider → Soll 8/3/3/1, Ist 8/3/3/1 ✓ | [Setup](https://wiki.bloodontheclocktower.com/Setup), [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller-Anzahl / Gesinnung | 20 − 15 = 5 ✓. 5 Traveller, `evil_max: 1` als Richtwert – deckt sich mit Wiki („einer, manchmal zwei“); kein harter Deckel | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Bluffs | Fool, Gambler, Grandmother; Alt. Pacifist: alle gut, nicht im Spiel, kein Drunk/Lunatic ✓ | Charakterliste der Variante |
| Nacht 1 | deckt sich mit `python -m botc nightorder` | Werkzeug |
| Lunatic | korrekt: Minions-Hinweis auf so viele beliebige Spieler wie Minions, 3 Bluffs (dürfen im Spiel sein); Dämon sieht Lunatic-Token und dessen Ziele; Ziele ohne Wirkung. Abweichender Dämon (`lunatic_as`) ist laut Wiki erlaubt. | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |
| Pukka | korrekt: vergiftet ab Nacht 1, Vorgänger stirbt in der nächsten Nacht | [Pukka](https://wiki.bloodontheclocktower.com/Pukka) |
| Godfather-Info/-Kill | korrekt: Nacht 1 Outsider-Rollen; Zusatzkill nur nach Outsider-Tod am Tag, max. einer pro Nacht | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Godfather-Beispiel Tinker | korrekt, Tinker ist im Spiel | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Minion-/Dämon-Info, Mastermind, Assassin, Devil's Advocate | korrekt (DA: lebender Spieler, nicht derselbe wie letzte Nacht; wacht auch in Nacht 1) | [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate), regeldetails.md |
| Exil | korrekt: ≥ Hälfte aller Spieler inkl. Tote, Fähigkeiten wirken nicht | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Traveller-Pool „empfohlen“ | Anmerkung: Die Wiki-Seite nennt Apprentice, Matron, Judge, Bishop, Voudon nur als **BMR-Traveller**, eine Empfehlungsliste gibt es dort nur für TB. „Alle fünf empfohlenen Traveller“ → „Alle fünf Traveller aus Bad Moon Rising“. | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice-Hinweis | Anmerkung: „wacht in Nacht 1 auf“ ist ungenau – er wacht in der **ersten Nacht nach seinem Eintritt** (Traveller können später einsteigen). Text auf „in seiner ersten Nacht“ ändern. | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |

**Urteil: BESTANDEN MIT ANMERKUNGEN**

- „empfohlenen“ umformulieren; Apprentice-Formulierung.

## Balance-Kritik

Kennzahlen: `python3 -m botc score`, gerechnet gegen die 15er-Eichung (Traveller gehen nicht ein).

### bmr-20-einsteiger (z = +0,35, P37)
- **Traveller (Hauptproblem):** Fünf Traveller brauchen alle fünf empfohlenen Rollen, also sitzen Bishop **und** Voudon zwingend gleichzeitig in einer Einsteiger-Runde. Die übernommene Notiz „zuerst Apprentice, Matron oder Judge“ ist hier unerfüllbar. Mit einem guten Voudon dürfen nur noch der Voudon und die Toten abstimmen, mit einem guten Bishop nominiert nur noch der Storyteller. Das überfordert Neulinge mehr als jede Rollenwahl im Kern.
- **Böse optimal:** Der Po lädt auf; die Bluffs Fool, Sailor und Gambler passen (der Gambler kann eine „falsche Wette“ vorschieben). Der Devil's Advocate schützt, und am Ende kommt der Mastermind-Tag.
- **Gut optimal:** Grandmother, Chambermaid und Gossip, kein Gambler. Dagegen stehen Innkeeper, Tea Lady, Pacifist, Courtier, Minstrel und Professor: wieder schutzreich und eher infoarm. Gut gewinnt über Hinrichtungsmasse; z ist plausibel.
- **Abwechslung:** Dieselben Minions wie 20-F; Courtier und Minstrel zum vierten Mal in einer Einsteiger-Variante.
- **Urteil: ÜBERARBEITEN** (nur Traveller und Notiz, der Kern ist OK). Entweder für Einsteiger ausdrücklich einfache Traveller anderer Editionen (z. B. Scapegoat, Gunslinger, Beggar) zulassen, oder offen sagen, dass Bishop und Voudon dabei sind, und den Ablauf in `tips` erklären. Optional `courtier → gambler` für mehr Info (z = −0,28, P16; laut Heuristik böser, nach meinem Urteil besser für Neulinge). Bluffs dann `fool, sailor, courtier`.

### bmr-20-mondfinsternis – Mondfinsternis (z = −0,03, P63)
- **Maximal schutzreich:** Innkeeper, Tea Lady, Sailor, Fool und Pacifist sind dabei, dazu der Devil's Advocate. Damit sind alle sechs Rollen aus dem Lint `bmr-zombuul-stall` im Spiel. Info liefern nur Gambler, Gossip und Chambermaid; Grandmother und Exorcist fehlen. Für ein 20er-Spiel bedeutet das viele zähe Tage und wenig Anhaltspunkte.
- **Böse optimal:** Verhinderte Tode schaffen Tage ohne Tod, und der Zombuul tötet. Er kann das vergiftete Ziel des Lunatic (der sich für den Pukka hält) der Vornacht nehmen und so dessen Rolle bestätigen. Das Moonchild reißt einen Guten mit. Die Bluffs (Professor, Courtier, Grandmother) passen und meiden korrekt den Fool.
- **Gut optimal:** Die Chambermaid ist das einzige Werkzeug gegen das Wach-Muster des Zombuul; Gut rät lange.
- **Urteil: ÜBERARBEITEN.** `fool → grandmother` (z = −0,03, P63 unverändert). Bluffs dann `professor, courtier, exorcist`; den Fool nicht als Bluff vergeben (Zombuul-Scheintod). So hat Gut eine sichere Startinfo und es gibt einen Verhinderer weniger.

### bmr-20-der-letzte-akt – Der letzte Akt (z = −0,28, P84)
- **Böse optimal:** Der Pukka vergiftet Chambermaid und Gossip. Sterben Tinker oder Moonchild bei Tag, tötet der Godfather. Das Moonchild reißt beim Tod einen Guten mit, der Assassin tötet einmal sicher. Die Bluffs Fool, Gambler und Grandmother passen gut zum Pukka.
- **Gut optimal:** Nur 8 Townsfolk; Info liefern Chambermaid, Gossip und Exorcist, ohne Grandmother und Gambler, und alles steht unter Gift. Ich halte das für klar böse-lastig (etwa −1), nicht für −0,28. Die Heuristik unterschätzt Pukka-Gift auf wenig Info.
- **Storyteller-Last:** Lunatic als Zombuul, Pukka, Godfather +1, Tinker, Moonchild und fünf Traveller einschließlich Bishop und Voudon. Für „experte“ gewollt, aber an der Grenze des Leitbaren. Ein Lunatic als Zombuul gab es schon in 16-X.
- **Urteil: OK MIT ANMERKUNGEN.** Eine Inforolle mehr wäre mein Vorschlag: `tealady → grandmother`, Bluffs dann `fool, gambler, pacifist`. Die Heuristik wertet das als *böser* (z = −0,54, P84), ich halte es für gut-freundlicher, weil gegen Pukka-Gift die Info fehlt und nicht der Schutz (siehe Feedback im Block-Bericht). Ohne Tausch in `rationale` ehrlich „deutlich böse-lastig“ schreiben.

## Regelprüfung (Runde 2)

Geprüft: Commit 7302a65 (`git show HEAD -- setups/`). `python3 -m botc validate ../setups/bad-moon-rising -v`: 0 Fehler, 0 Warnungen, nur Hinweise, keine Quittierung nötig. Die `first_night`-Listen aller Varianten stimmen wortgleich mit `python3 -m botc nightorder` überein. Basis bei 15+ Spielern ohne Traveller: 9 Townsfolk / 2 Outsider / 3 Minions / 1 Dämon; Traveller = Spieler − 15; Godfather ±1 Outsider. Kein empfohlener Bluff und keine Alternative ist im Spiel.
In dieser Runde neu gelesen: [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul) (der erste Scheintod setzt den Marker „heute gestorben“, also greift der Zombuul in dieser Nacht nicht an), [Tinker](https://wiki.bloodontheclocktower.com/Tinker) (der Wiki-Tipp empfiehlt Minions und dem Zombuul ausdrücklich den Tinker-Bluff) und [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) (laut dem Zombuul-Beispiel wacht ein Lunatic, der sich für den Zombuul hält, „nicht oft“ auf). Goon, Godfather, Moonchild und Travellers sind schon in `knowledge/regeldetails.md` belegt.

### bmr-20-einsteiger
Verteilung nachgerechnet: 9/2/3/1 = 15, 5 Traveller.

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Apprentice „in seiner ersten Nacht“ | behoben | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |
| `evil_max: 0` begründet | ja, als bewusste Einsteiger-Entscheidung mit Wiki-Richtwert | Travellers |
| Nacht 1 | identisch mit `nightorder` | Tool |
| Pool-Hinweis (5 Traveller, Pool aus 5 Rollen) | ehrlich: Bishop und Voudon sind nötig und werden genannt | Travellers |

**Urteil: BESTANDEN**

### bmr-20-mondfinsternis
Verteilung nachgerechnet: 9/2/3/1 = 15, 5 Traveller.

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Traveller „aus Bad Moon Rising“ statt „empfohlen“ | behoben | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice „in seiner ersten Nacht“ | behoben | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |
| Nacht 1 | identisch mit `nightorder` | Tool |
| Tausch Fool→Grandmother | Grandmother in Nacht 1 ergänzt | Grandmother |
| Lunatic als Schein-Pukka in Nacht 1 | korrekt ergänzt | Lunatic |
| DA kann den „toten“ Zombuul nicht wählen | korrekt | Devil's Advocate |
| Bluffs Professor/Courtier/Tinker, Alternative Goon | gültig, nicht im Spiel; kein Fool-Bluff; Outsider-Bluffs erklärt (2 echte Outsider plus Claim ist ohne Godfather bei bis zu 2 öffentlichen Outsidern stimmig, weil sich der Lunatic für den Dämon hält) | Tinker, Goon |

**Urteil: BESTANDEN**

### bmr-20-der-letzte-akt
Verteilung nachgerechnet: 8/3/3/1 (Godfather +1) = 15, 5 Traveller.

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Godfather-Beispiel ohne Outsider außerhalb des Spiels | behoben (Hinweis auf eine überlebte Hinrichtung; mit DA, Tea Lady, Pacifist bzw. Fool zutreffend) | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller „aus Bad Moon Rising“ statt „empfohlen“ | behoben | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice „in seiner ersten Nacht“ | behoben | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |
| Nacht 1 | identisch mit `nightorder` | Tool |

**Urteil: BESTANDEN MIT ANMERKUNGEN**
- (Unverändert, nur der Hinweis zum Weckrhythmus gilt auch hier.) Lunatic als Zombuul: Laut dem Lunatic-Wiki (Zombuul-Beispiel) wacht er nur in Nächten, in denen auch ein Zombuul angreifen dürfte, also nach Tagen ohne Tod. Die Notiz „wird wie der Dämon geweckt“ sollte das ergänzen, sonst merkt der Lunatic, dass etwas nicht stimmt.

### Vorschlag für regeldetails.md
- **Zombuul-Bluffs, Erweiterung:** Der erste Scheintod des Zombuul zählt als Tod des Tages, er greift in dieser Nacht nicht an ([Zombuul](https://wiki.bloodontheclocktower.com/Zombuul), Beispiel). Darum ist neben dem Fool auch der **Moonchild**-Bluff riskant: Das öffentlich gewählte Ziel stirbt nicht, außer es ist böse oder geschützt, oder der Assassin springt ein. Der **Tinker** ist dagegen ein vom Wiki empfohlener Zombuul-Bluff ([Tinker](https://wiki.bloodontheclocktower.com/Tinker)).
- **Lunatic als Zombuul:** Er wacht nur in Nächten, in denen ein Zombuul angreifen dürfte ([Lunatic](https://wiki.bloodontheclocktower.com/Lunatic), Zombuul-Beispiel).
