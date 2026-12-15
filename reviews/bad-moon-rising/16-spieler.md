# Prüfbericht Bad Moon Rising – 16 Spieler

## Regelprüfung

`python3 -m botc validate`: 0 Fehler, 0 Warnungen; nur Hinweise (bmr-zombuul-stall, bmr-courtier-minstrel, bmr-zombuul-fool-bluff, bmr-lunatic-pukka) – keine Quittierung nötig. Kein Fool-Bluff bei Zombuul-Varianten. Verteilung, Bluffs und Nacht-1-Liste unabhängig nachgerechnet.

### bmr-16-einsteiger

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Basis 15: 9/2/3/1. kein Modifikator → Soll 9/2/3/1, Ist 9/2/3/1 ✓ | [Setup](https://wiki.bloodontheclocktower.com/Setup), [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller-Anzahl / Gesinnung | 16 − 15 = 1 ✓. 1 Traveller, gut – entspricht Wiki („fast immer gut“) | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Bluffs | Tea Lady, Professor, Exorcist: alle gut, nicht im Spiel, kein Drunk/Lunatic ✓ | Charakterliste der Variante |
| Nacht 1 | deckt sich mit `python -m botc nightorder` | Werkzeug |
| Zombuul | korrekt (Kill nur nach Tag ohne Tod, Scheintod). Optional ergänzen: Devil's Advocate kann den als tot registrierenden Zombuul nicht wählen. | [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul), [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate) |
| Moonchild | korrekt (öffentliche Wahl, guter Spieler stirbt nachts, Geschützte nicht) | [Moonchild](https://wiki.bloodontheclocktower.com/Moonchild) |
| Minion-/Dämon-Info, Mastermind, Assassin, Devil's Advocate | korrekt (DA: lebender Spieler, nicht derselbe wie letzte Nacht; wacht auch in Nacht 1) | [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate), regeldetails.md |
| Exil | korrekt: ≥ Hälfte aller Spieler inkl. Tote, Fähigkeiten wirken nicht | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice-Hinweis | Anmerkung: „wacht in Nacht 1 auf“ ist ungenau – er wacht in der **ersten Nacht nach seinem Eintritt** (Traveller können später einsteigen). Text auf „in seiner ersten Nacht“ ändern. | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |

**Urteil: BESTANDEN MIT ANMERKUNGEN**

- Apprentice-Formulierung korrigieren.

### bmr-16-der-pate-wacht

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Basis 15: 9/2/3/1. Godfather −1 Outsider → Soll 10/1/3/1, Ist 10/1/3/1 ✓ | [Setup](https://wiki.bloodontheclocktower.com/Setup), [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller-Anzahl / Gesinnung | 16 − 15 = 1 ✓. 1 Traveller, gut – entspricht Wiki („fast immer gut“) | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Bluffs | Sailor, Courtier, Exorcist: alle gut, nicht im Spiel, kein Drunk/Lunatic ✓ | Charakterliste der Variante |
| Nacht 1 | deckt sich mit `python -m botc nightorder` | Werkzeug |
| Lunatic | korrekt: Minions-Hinweis auf so viele beliebige Spieler wie Minions, 3 Bluffs (dürfen im Spiel sein); Dämon sieht Lunatic-Token und dessen Ziele; Ziele ohne Wirkung. Abweichender Dämon (`lunatic_as`) ist laut Wiki erlaubt. | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |
| Po | korrekt: ab Nacht 2; nach „niemand“ drei Ziele | [Po](https://wiki.bloodontheclocktower.com/Po) |
| Godfather-Info/-Kill | korrekt: Nacht 1 Outsider-Rollen; Zusatzkill nur nach Outsider-Tod am Tag, max. einer pro Nacht | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Godfather-Beispiel „z. B. Tinker“ | **FEHLER**: Tinker ist nicht im Spiel (Beispiel mit Rolle außerhalb des Beutels, regeldetails.md). Einziger Outsider hier: der Lunatic. Ersetzen durch „Stirbt tagsüber ein Outsider (hier nur der Lunatic) …“. | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Minion-/Dämon-Info, Mastermind, Assassin, Devil's Advocate | korrekt (DA: lebender Spieler, nicht derselbe wie letzte Nacht; wacht auch in Nacht 1) | [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate), regeldetails.md |
| Exil | korrekt: ≥ Hälfte aller Spieler inkl. Tote, Fähigkeiten wirken nicht | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Traveller-Pool „empfohlen“ | Anmerkung: Die Wiki-Seite nennt Apprentice, Matron, Judge, Bishop, Voudon nur als **BMR-Traveller**, eine Empfehlungsliste gibt es dort nur für TB. „Alle fünf empfohlenen Traveller“ → „Alle fünf Traveller aus Bad Moon Rising“. | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice-Hinweis | Anmerkung: „wacht in Nacht 1 auf“ ist ungenau – er wacht in der **ersten Nacht nach seinem Eintritt** (Traveller können später einsteigen). Text auf „in seiner ersten Nacht“ ändern. | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |

**Urteil: DURCHGEFALLEN**

- watch_out Godfather: „(Hinrichtung oder z. B. Tinker)“ ersetzen, z. B. „Stirbt tagsüber ein Outsider (hier nur der Lunatic) …“ – Tinker ist nicht im Spiel.
- „empfohlenen“ Traveller umformulieren; Apprentice-Formulierung korrigieren.

### bmr-16-giftnebel

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Basis 15: 9/2/3/1. kein Modifikator → Soll 9/2/3/1, Ist 9/2/3/1 ✓ | [Setup](https://wiki.bloodontheclocktower.com/Setup), [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller-Anzahl / Gesinnung | 16 − 15 = 1 ✓. 1 Traveller, gut – entspricht Wiki („fast immer gut“) | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Bluffs | Fool, Sailor, Courtier; Alt. Chambermaid: alle gut, nicht im Spiel, kein Drunk/Lunatic ✓ | Charakterliste der Variante |
| Nacht 1 | deckt sich mit `python -m botc nightorder` | Werkzeug |
| Lunatic | korrekt: Minions-Hinweis auf so viele beliebige Spieler wie Minions, 3 Bluffs (dürfen im Spiel sein); Dämon sieht Lunatic-Token und dessen Ziele; Ziele ohne Wirkung. Abweichender Dämon (`lunatic_as`) ist laut Wiki erlaubt. | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |
| Pukka | korrekt: vergiftet ab Nacht 1, Vorgänger stirbt in der nächsten Nacht | [Pukka](https://wiki.bloodontheclocktower.com/Pukka) |
| Goon | korrekt | [Goon](https://wiki.bloodontheclocktower.com/Goon) |
| Minion-/Dämon-Info, Mastermind, Assassin, Devil's Advocate | korrekt (DA: lebender Spieler, nicht derselbe wie letzte Nacht; wacht auch in Nacht 1) | [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate), regeldetails.md |
| Exil | korrekt: ≥ Hälfte aller Spieler inkl. Tote, Fähigkeiten wirken nicht | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Traveller-Pool „empfohlen“ | Anmerkung: Die Wiki-Seite nennt Apprentice, Matron, Judge, Bishop, Voudon nur als **BMR-Traveller**, eine Empfehlungsliste gibt es dort nur für TB. „Alle fünf empfohlenen Traveller“ → „Alle fünf Traveller aus Bad Moon Rising“. | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice-Hinweis | Anmerkung: „wacht in Nacht 1 auf“ ist ungenau – er wacht in der **ersten Nacht nach seinem Eintritt** (Traveller können später einsteigen). Text auf „in seiner ersten Nacht“ ändern. | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |

**Urteil: BESTANDEN MIT ANMERKUNGEN**

- „empfohlenen“ umformulieren; Apprentice-Formulierung.

### Vorschlag für regeldetails.md (gilt für den ganzen Block 16–20)
- **Traveller-Pool BMR:** Das Wiki nennt Apprentice, Matron, Judge, Bishop, Voudon als Traveller der Edition, eine Empfehlungsliste gibt es nur für TB – nicht „empfohlen“ nennen. [Travellers](https://wiki.bloodontheclocktower.com/Travellers)
- **Böse Traveller:** 1 Traveller fast immer gut; bei 3–5 Travellern „einen, manchmal zwei“ böse. `evil_max: 0` ab 3 Travellern ist eine Abweichung und muss begründet werden. [Travellers](https://wiki.bloodontheclocktower.com/Travellers)
- **Apprentice:** wacht in der ersten Nacht **nach seinem Eintritt** (nicht zwingend Nacht 1); nur Fähigkeiten vom Charakterbogen. [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice)
- **Godfather-Hinweis:** Beispiele für Outsider-Tode nur mit Outsidern im Beutel (das Wiki-Beispiel ist ein hingerichteter Lunatic). [Godfather](https://wiki.bloodontheclocktower.com/Godfather)
- **Lunatic:** Die Ziele des Lunatic sind nicht öffentlich und wirken nicht – „Gut sieht zwei Dämon-Muster“ ist falsch. `lunatic_as` darf ein anderer Dämon sein. [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic)
- **Devil's Advocate + Zombuul:** Der DA kann den als tot registrierenden Zombuul nicht wählen. [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate)

## Balance-Kritik

Kennzahlen: `python3 -m botc score` (Stand Prüfung). 16–20 Spieler werden gegen die 15er-Eichung gerechnet; Traveller gehen nicht in z ein. 1 Rohpunkt ≈ 0,25 z.

### bmr-16-einsteiger – Der lange Tag (z = +0,60, P37)
- **Böse optimal:** Der Devil's Advocate schützt gezielt den wahrscheinlichsten Hinrichtungskandidaten; überlebt er (oder rettet der Pacifist einen Guten), gibt es einen Tag ohne Tod und der Zombuul darf töten. Ziele in Nacht 2/3 sind Chambermaid und Grandmother-Enkel. Die Bluffs sind erzwungen (außer dem Fool liegen nur Tea Lady, Professor und Exorcist außerhalb). Den Exorcist-Bluff deckt die Chambermaid auf: Der Zombuul wacht nach Tagen mit Tod nicht auf.
- **Gut optimal:** Hier ist die meiste Info des Blocks im Spiel (Grandmother, Chambermaid, Gambler, Gossip). Gut richtet jeden Tag hin, dann tötet der Zombuul nie, und Tote gibt es nachts nur durch Assassin, Moonchild, Gambler und Tinker. Bei 15 Kernspielern bleiben etwa 11 Hinrichtungen, um den Zombuul zweimal zu treffen. Das Spiel ist eher gut-lastig, wird aber sehr lang.
- **Einsteiger-Problem:** Zombuul-Scheintod und Mastermind-Zusatztag lassen das Spiel beide „unerklärlich“ weiterlaufen. Neulinge können die beiden Fälle nicht auseinanderhalten. Dazu kommen Courtier und Minstrel (zwei Konterrollen) sowie der Lint-Hinweis `bmr-zombuul-stall`.
- **Abwechslung:** Die Minions Devil's Advocate, Assassin und Mastermind sind dieselben wie in 16-X und in 10 der 15 Block-Varianten.
- **Urteil: OK MIT ANMERKUNGEN.** Vorschlag: `mastermind → godfather` (−1 Outsider), `tinker → fool`. Ergebnis: z = +0,85, P37, keine neuen Warnungen. Der Fool ist dann im Spiel, die Bluffs (Tea Lady, Professor, Exorcist) bleiben gültig. Damit fällt die doppelte „Spiel geht weiter“-Verwirrung weg, und der Godfather kommt in einen Block, in dem er fast fehlt.

### bmr-16-der-pate-wacht – Der Pate wacht (z = −0,03, P63)
- **Böse optimal:** Der Godfather hat als einzigen Outsider den Lunatic. Seine Zusatztötung kommt höchstens einmal, nämlich wenn Gut den Lunatic hinrichtet, und das tut Gut gern, weil der Lunatic sich wie ein Dämon verhält. Sonst ist der Godfather ein reiner Info-Minion. Der Po lädt auf, während der Lunatic als „Shabaloth“ Aufmerksamkeit zieht.
- **Schwache Tarnung:** Der Lunatic erwartet als Shabaloth zwei Tote pro Nacht, der Po liefert 0, 1 oder 3. Ab Nacht 2 ahnt der Lunatic, dass seine Wahl nichts bewirkt. Ein Lunatic als Zombuul oder Po würde zu den ruhigen Po-Nächten passen.
- **Gut optimal:** 10 Townsfolk mit allen vier Inforollen und dazu Tea Lady, Innkeeper, Fool, Pacifist, Professor und Minstrel. Die Dreifachtötung des Po wird stark abgefedert. Schutzreich; ich halte das Setup für leicht gut-lastig, nicht für −0,03.
- **Bluffs** (Sailor, Courtier, Exorcist) sind erzwungen und passen zum Po. Der Po wacht jede Nacht, die Chambermaid entlarvt den Exorcist-Bluff also nicht.
- **Abwechslung:** 16-F und 16-X haben beide Lunatic, Mastermind und Devil's Advocate.
- **Urteil: OK MIT ANMERKUNGEN.** `lunatic_as: shabaloth → zombuul` (z unverändert). Der Vorschlag `lunatic → tinker` gibt z = +0,22, fällt aber auf P16 und damit aus dem Profil „fortgeschritten“ – deshalb nicht empfohlen.

### bmr-16-giftnebel – Giftnebel (z = −0,28, P84)
- **Böse optimal:** Der Pukka vergiftet in Nacht 1 die Grandmother, Gut erhält dann einen falschen Enkel. Danach nimmt er Gambler oder Gossip ins Visier. Devil's Advocate und Mastermind sichern die Hinrichtungen ab. Die Bluffs (Fool, Sailor, Courtier) sind erzwungen und passen; der Fool ist für den Pukka ideal.
- **Gut optimal:** Es gibt keine Chambermaid. Info liefern Grandmother (nur Nacht 1), Gambler, Gossip und Exorcist, und alles davon ist unter Pukka-Gift unsicher. Gut gewinnt über den Exorcist auf dem Pukka und über Hinrichtungsdruck. Für „experte“ ist das angemessen.
- **Goon und Pukka:** Wählt der Pukka den Goon, ist er betrunken und der Goon wird böse. Das ist ein schöner Experten-Moment, für den Storyteller aber zusammen mit Lunatic (als Zombuul) und Pukka die volle Last.
- **Lunatic als Zombuul:** Wird er hingerichtet, stirbt er wirklich, obwohl er einen Scheintod erwartet. Das muss der Storyteller sauber führen.
- **Urteil: OK MIT ANMERKUNGEN.** Den Lunatic hier zu behalten ist sinnvoller als in 16-F. Ohne Lunatic (`lunatic → moonchild`) fällt das Setup auf P37 und damit aus dem Experten-Profil.

## Regelprüfung (Runde 2)

Geprüft: Commit 7302a65 (`git show HEAD -- setups/`). `python3 -m botc validate ../setups/bad-moon-rising -v`: 0 Fehler, 0 Warnungen, nur Hinweise, keine Quittierung nötig. Die `first_night`-Listen aller Varianten stimmen wortgleich mit `python3 -m botc nightorder` überein. Basis bei 15+ Spielern ohne Traveller: 9 Townsfolk / 2 Outsider / 3 Minions / 1 Dämon; Traveller = Spieler − 15; Godfather ±1 Outsider. Kein empfohlener Bluff und keine Alternative ist im Spiel.
In dieser Runde neu gelesen: [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul) (der erste Scheintod setzt den Marker „heute gestorben“, also greift der Zombuul in dieser Nacht nicht an), [Tinker](https://wiki.bloodontheclocktower.com/Tinker) (der Wiki-Tipp empfiehlt Minions und dem Zombuul ausdrücklich den Tinker-Bluff) und [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) (laut dem Zombuul-Beispiel wacht ein Lunatic, der sich für den Zombuul hält, „nicht oft“ auf). Goon, Godfather, Moonchild und Travellers sind schon in `knowledge/regeldetails.md` belegt.

### bmr-16-einsteiger
Verteilung nachgerechnet: 10/1/3/1 (Godfather −1) = 15, 1 Traveller.

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Godfather-Beispiel ohne Outsider außerhalb des Spiels | behoben (Hinweis auf eine überlebte Hinrichtung; mit DA, Tea Lady, Pacifist bzw. Fool zutreffend) | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Apprentice „in seiner ersten Nacht“ | behoben | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |
| `evil_max: 0` begründet | ja, als bewusste Einsteiger-Entscheidung mit Wiki-Richtwert | Travellers |
| Nacht 1 | identisch mit `nightorder` | Tool |
| Tausch Mastermind→Godfather, Tinker→Fool | konsistent; Godfather-Zeile in Nacht 1, Verteilungszeile, Quellen und Rationale („tötet, wenn das Moonchild tagsüber stirbt“) passen | Godfather |
| Bluffs Professor/Tinker/Goon | gültig, nicht im Spiel; Tinker für den Zombuul vom Wiki empfohlen; Goon-Notiz zutreffend | Tinker, [Goon](https://wiki.bloodontheclocktower.com/Goon) |
| DA kann den als tot registrierenden Zombuul nicht wählen | korrekt | [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate) |
| Zombuul: „nur ein tatsächlicher Tod zählt“ | korrekt | Zombuul |

**Urteil: BESTANDEN**

### bmr-16-der-pate-wacht
Verteilung nachgerechnet: 10/1/3/1 (Godfather −1) = 15, 1 Traveller.

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Godfather-Beispiel ohne Outsider außerhalb des Spiels | behoben (Hinweis auf eine überlebte Hinrichtung; mit DA, Tea Lady, Pacifist bzw. Fool zutreffend) | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller „aus Bad Moon Rising“ statt „empfohlen“ | behoben | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice „in seiner ersten Nacht“ | behoben | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |
| Nacht 1 | identisch mit `nightorder` | Tool |
| `lunatic_as: zombuul` | zulässig; in Nacht 1 wird zu Recht kein Ziel gewählt | Lunatic |
| Alternative Tinker | gültig, Notiz zutreffend | Tinker |
| Weckrhythmus des Lunatic | fehlt (siehe Anmerkung) | Lunatic |

**Urteil: BESTANDEN MIT ANMERKUNGEN**
- Lunatic als Zombuul: Laut dem Lunatic-Wiki (Zombuul-Beispiel) wacht er nur in Nächten, in denen auch ein Zombuul angreifen dürfte, also nach Tagen ohne Tod. Die Notiz „wird wie der Dämon geweckt“ sollte das ergänzen, sonst merkt der Lunatic, dass etwas nicht stimmt.

### bmr-16-giftnebel
Verteilung nachgerechnet: 9/2/3/1 = 15, 1 Traveller.

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Traveller „aus Bad Moon Rising“ statt „empfohlen“ | behoben | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice „in seiner ersten Nacht“ | behoben | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |
| Nacht 1 | identisch mit `nightorder` | Tool |

**Urteil: BESTANDEN MIT ANMERKUNGEN**
- (Unverändert, nur der Hinweis zum Weckrhythmus gilt auch hier.) Lunatic als Zombuul: Laut dem Lunatic-Wiki (Zombuul-Beispiel) wacht er nur in Nächten, in denen auch ein Zombuul angreifen dürfte, also nach Tagen ohne Tod. Die Notiz „wird wie der Dämon geweckt“ sollte das ergänzen, sonst merkt der Lunatic, dass etwas nicht stimmt.

### Vorschlag für regeldetails.md
- **Zombuul-Bluffs, Erweiterung:** Der erste Scheintod des Zombuul zählt als Tod des Tages, er greift in dieser Nacht nicht an ([Zombuul](https://wiki.bloodontheclocktower.com/Zombuul), Beispiel). Darum ist neben dem Fool auch der **Moonchild**-Bluff riskant: Das öffentlich gewählte Ziel stirbt nicht, außer es ist böse oder geschützt, oder der Assassin springt ein. Der **Tinker** ist dagegen ein vom Wiki empfohlener Zombuul-Bluff ([Tinker](https://wiki.bloodontheclocktower.com/Tinker)).
- **Lunatic als Zombuul:** Er wacht nur in Nächten, in denen ein Zombuul angreifen dürfte ([Lunatic](https://wiki.bloodontheclocktower.com/Lunatic), Zombuul-Beispiel).
