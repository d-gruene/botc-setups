# Prüfbericht Bad Moon Rising – 17 Spieler

## Regelprüfung

`python3 -m botc validate`: 0 Fehler, 0 Warnungen; nur Hinweise (bmr-zombuul-stall, bmr-courtier-minstrel, bmr-zombuul-fool-bluff, bmr-lunatic-pukka) – keine Quittierung nötig. Kein Fool-Bluff bei Zombuul-Varianten. Verteilung, Bluffs und Nacht-1-Liste unabhängig nachgerechnet.

### bmr-17-einsteiger

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Basis 15: 9/2/3/1. kein Modifikator → Soll 9/2/3/1, Ist 9/2/3/1 ✓ | [Setup](https://wiki.bloodontheclocktower.com/Setup), [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller-Anzahl / Gesinnung | 17 − 15 = 2 ✓. 2 Traveller, `evil_max: 0` – vertretbar (Wiki: etwa ein Drittel böse ist Häufigkeit) | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Bluffs | Innkeeper, Tea Lady, Gambler; Alt. Grandmother: alle gut, nicht im Spiel, kein Drunk/Lunatic ✓ | Charakterliste der Variante |
| Nacht 1 | deckt sich mit `python -m botc nightorder` | Werkzeug |
| Po | korrekt: ab Nacht 2; nach „niemand“ drei Ziele | [Po](https://wiki.bloodontheclocktower.com/Po) |
| Moonchild | korrekt (öffentliche Wahl, guter Spieler stirbt nachts, Geschützte nicht) | [Moonchild](https://wiki.bloodontheclocktower.com/Moonchild) |
| Minion-/Dämon-Info, Mastermind, Assassin, Devil's Advocate | korrekt (DA: lebender Spieler, nicht derselbe wie letzte Nacht; wacht auch in Nacht 1) | [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate), regeldetails.md |
| Exil | korrekt: ≥ Hälfte aller Spieler inkl. Tote, Fähigkeiten wirken nicht | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice-Hinweis | Anmerkung: „wacht in Nacht 1 auf“ ist ungenau – er wacht in der **ersten Nacht nach seinem Eintritt** (Traveller können später einsteigen). Text auf „in seiner ersten Nacht“ ändern. | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |

**Urteil: BESTANDEN MIT ANMERKUNGEN**

- Apprentice-Formulierung.

### bmr-17-zwei-maeuler

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Basis 15: 9/2/3/1. kein Modifikator → Soll 9/2/3/1, Ist 9/2/3/1 ✓ | [Setup](https://wiki.bloodontheclocktower.com/Setup), [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller-Anzahl / Gesinnung | 17 − 15 = 2 ✓. 2 Traveller, `evil_max: 0` – vertretbar (Wiki: etwa ein Drittel böse ist Häufigkeit) | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Bluffs | Fool, Courtier, Grandmother; Alt. Minstrel: alle gut, nicht im Spiel, kein Drunk/Lunatic ✓ | Charakterliste der Variante |
| Nacht 1 | deckt sich mit `python -m botc nightorder` | Werkzeug |
| Lunatic | korrekt: Minions-Hinweis auf so viele beliebige Spieler wie Minions, 3 Bluffs (dürfen im Spiel sein); Dämon sieht Lunatic-Token und dessen Ziele; Ziele ohne Wirkung. Abweichender Dämon (`lunatic_as`) ist laut Wiki erlaubt. | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |
| Shabaloth | korrekt: ab Nacht 2 zwei Ziele; Wiederbelebung eines in der Vornacht Gewählten liegt beim Storyteller | [Shabaloth](https://wiki.bloodontheclocktower.com/Shabaloth) |
| Minion-/Dämon-Info, Mastermind, Assassin, Devil's Advocate | korrekt (DA: lebender Spieler, nicht derselbe wie letzte Nacht; wacht auch in Nacht 1) | [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate), regeldetails.md |
| Exil | korrekt: ≥ Hälfte aller Spieler inkl. Tote, Fähigkeiten wirken nicht | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Traveller-Pool „empfohlen“ | Anmerkung: Die Wiki-Seite nennt Apprentice, Matron, Judge, Bishop, Voudon nur als **BMR-Traveller**, eine Empfehlungsliste gibt es dort nur für TB. „Alle fünf empfohlenen Traveller“ → „Alle fünf Traveller aus Bad Moon Rising“. | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice-Hinweis | Anmerkung: „wacht in Nacht 1 auf“ ist ungenau – er wacht in der **ersten Nacht nach seinem Eintritt** (Traveller können später einsteigen). Text auf „in seiner ersten Nacht“ ändern. | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |

**Urteil: BESTANDEN MIT ANMERKUNGEN**

- „empfohlenen“ umformulieren; Apprentice-Formulierung.

### bmr-17-untote-maske

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Basis 15: 9/2/3/1. kein Modifikator → Soll 9/2/3/1, Ist 9/2/3/1 ✓ | [Setup](https://wiki.bloodontheclocktower.com/Setup), [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller-Anzahl / Gesinnung | 17 − 15 = 2 ✓. 2 Traveller, `evil_max: 0` – vertretbar (Wiki: etwa ein Drittel böse ist Häufigkeit) | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Bluffs | Sailor, Tea Lady, Courtier: alle gut, nicht im Spiel, kein Drunk/Lunatic ✓ | Charakterliste der Variante |
| Nacht 1 | deckt sich mit `python -m botc nightorder` | Werkzeug |
| Lunatic | korrekt: Minions-Hinweis auf so viele beliebige Spieler wie Minions, 3 Bluffs (dürfen im Spiel sein); Dämon sieht Lunatic-Token und dessen Ziele; Ziele ohne Wirkung. Abweichender Dämon (`lunatic_as`) ist laut Wiki erlaubt. | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |
| Zombuul | korrekt (Kill nur nach Tag ohne Tod, Scheintod). Optional ergänzen: Devil's Advocate kann den als tot registrierenden Zombuul nicht wählen. | [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul), [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate) |
| Goon | korrekt | [Goon](https://wiki.bloodontheclocktower.com/Goon) |
| Minion-/Dämon-Info, Mastermind, Assassin, Devil's Advocate | korrekt (DA: lebender Spieler, nicht derselbe wie letzte Nacht; wacht auch in Nacht 1) | [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate), regeldetails.md |
| Exil | korrekt: ≥ Hälfte aller Spieler inkl. Tote, Fähigkeiten wirken nicht | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Traveller-Pool „empfohlen“ | Anmerkung: Die Wiki-Seite nennt Apprentice, Matron, Judge, Bishop, Voudon nur als **BMR-Traveller**, eine Empfehlungsliste gibt es dort nur für TB. „Alle fünf empfohlenen Traveller“ → „Alle fünf Traveller aus Bad Moon Rising“. | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice-Hinweis | Anmerkung: „wacht in Nacht 1 auf“ ist ungenau – er wacht in der **ersten Nacht nach seinem Eintritt** (Traveller können später einsteigen). Text auf „in seiner ersten Nacht“ ändern. | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |

**Urteil: BESTANDEN MIT ANMERKUNGEN**

- „empfohlenen“ umformulieren; Apprentice-Formulierung.

## Balance-Kritik

Kennzahlen: `python3 -m botc score`, gerechnet gegen die 15er-Eichung (Traveller gehen nicht ein).

### bmr-17-einsteiger – Aufladen (z = +0,60, P37)
- **Infoarm, schutzreich:** Echte Nacht-Info liefert nur die Chambermaid; dazu kommen Gossip und Exorcist. Grandmother und Gambler fehlen. Dem stehen Sailor, Fool, Pacifist, Exorcist, Courtier, Minstrel und Professor gegenüber. Das ist genau das bekannte Muster „zu schutzreich, zu infoarm“, und das ausgerechnet in einer Einsteiger-Variante. Der Lint `bmr-low-info-beginner` (≤ 1) greift trotzdem nicht.
- **Böse optimal:** Der Po lädt in Nacht 2 auf und tötet in Nacht 3 drei Spieler, darunter Chambermaid und Exorcist. Die Bluffs Innkeeper und Tea Lady erklären die ruhige Nacht perfekt. Die Bluff-Wahl ist hier gut.
- **Gut optimal:** Ruhige Nächte sind mehrdeutig: Po lädt auf, Sailor oder Fool wurden getroffen, der Exorcist hat geblockt, oder der Devil's Advocate wirkt. Neulinge können daraus nichts lesen. Gut findet den Dämon realistisch erst über den Courtier-Treffer und Hinrichtungsdruck.
- **Abwechslung:** Alle drei 17er-Varianten haben Devil's Advocate, Assassin und Mastermind.
- **Urteil: ÜBERARBEITEN.** `fool → grandmother` (z = +0,60, P37 unverändert). Die Bluff-Alternative `grandmother` durch `fool` ersetzen. Optional zusätzlich `pacifist → gambler` (z = +0,35); das fällt allerdings auf P16 und bleibt erlaubt, weil Einsteiger bei 0–55 liegen.

### bmr-17-zwei-maeuler – Zwei Mäuler (z = −0,03, P63)
- **Böse optimal:** Der Shabaloth sieht die Ziele des Lunatic, der sich für den Pukka hält, und kann dessen vergiftetes Ziel der Vornacht als einen seiner zwei Kills nehmen. So bestätigt er dem Lunatic dessen Rolle und gibt Gut einen glaubwürdigen falschen Dämon. Das ist eine sehr starke Tarnung.
- **Gut optimal:** Chambermaid, Gambler, Gossip und Exorcist. Der Exorcist auf dem Shabaloth stoppt beide Kills, und die Chambermaid kann den Dämon über sein nächtliches Aufwachen verfolgen. Der Schutz (Innkeeper, Sailor, Tea Lady) passt zur Tödlichkeit. Ausgeglichen; ich stimme z zu.
- **Bluffs** (Fool, Courtier, Grandmother) passen zum Shabaloth: Der Fool erklärt einen überlebten Angriff, die Grandmother ist nicht prüfbar.
- **Moonchild und Shabaloth** ohne Godfather: kein Ketten-Lint. Trotzdem sind das 2 + 1 Tote pro Nacht plus Assassin. Das ist bei 15 Kernspielern vertretbar.
- **Urteil: OK MIT ANMERKUNGEN** (wegen der Abwechslung, siehe 17-X).

### bmr-17-untote-maske – Untote Maske (z = −0,03, P84)
- **Schwierigkeit verkehrt:** Diese Experten-Variante hat mit Grandmother, Chambermaid, Gambler, Gossip und Exorcist die meiste Info aller 17er. Die Einsteiger-Variante hat die wenigste.
- **Böse optimal:** Der Lunatic lädt als „Po“ auf, und genau dann tötet auch der Zombuul nicht. Die Tarnung passt gut. Devil's Advocate, Pacifist und Innkeeper schaffen Tage ohne Tod und füttern damit den Zombuul (Lint-Hinweis `bmr-zombuul-stall`). Bluffs: Sailor ist für den Zombuul gut, Courtier auch. Der Tea-Lady-Bluff ist riskant, weil der „tote“ Zombuul nicht mehr als lebender Nachbar zählt.
- **Gut optimal:** Die Chambermaid auf dem Verdächtigen entlarvt den Zombuul über sein Wach-Muster (er wacht nach Tagen mit Tod nicht). Der Zombuul muss zweimal gefunden werden, dazu kommt der Mastermind-Tag.
- **Abwechslung:** Die dritte 17er-Variante hat dieselben Minions (Devil's Advocate, Assassin, Mastermind) und die zweite mit Lunatic.
- **Urteil: ÜBERARBEITEN.** `devilsadvocate → godfather` (+1 Outsider: `tinker`), dafür `pacifist` raus. Ergebnis: z = −1,04, P84, im Experten-Profil. Neu: Godfather-Kills nach Hinrichtungen von Goon oder Tinker, weniger Verhinderer für den Zombuul, und das Setup ist echte Experten-Kost. Godfather in `first_night` ergänzen.

## Regelprüfung (Runde 2)

Geprüft: Commit 7302a65 (`git show HEAD -- setups/`). `python3 -m botc validate ../setups/bad-moon-rising -v`: 0 Fehler, 0 Warnungen, nur Hinweise, keine Quittierung nötig. Die `first_night`-Listen aller Varianten stimmen wortgleich mit `python3 -m botc nightorder` überein. Basis bei 15+ Spielern ohne Traveller: 9 Townsfolk / 2 Outsider / 3 Minions / 1 Dämon; Traveller = Spieler − 15; Godfather ±1 Outsider. Kein empfohlener Bluff und keine Alternative ist im Spiel.
In dieser Runde neu gelesen: [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul) (der erste Scheintod setzt den Marker „heute gestorben“, also greift der Zombuul in dieser Nacht nicht an), [Tinker](https://wiki.bloodontheclocktower.com/Tinker) (der Wiki-Tipp empfiehlt Minions und dem Zombuul ausdrücklich den Tinker-Bluff) und [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) (laut dem Zombuul-Beispiel wacht ein Lunatic, der sich für den Zombuul hält, „nicht oft“ auf). Goon, Godfather, Moonchild und Travellers sind schon in `knowledge/regeldetails.md` belegt.

### bmr-17-einsteiger
Verteilung nachgerechnet: 9/2/3/1 = 15, 2 Traveller.

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Apprentice „in seiner ersten Nacht“ | behoben | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |
| `evil_max: 0` begründet | ja, als bewusste Einsteiger-Entscheidung mit Wiki-Richtwert | Travellers |
| Nacht 1 | identisch mit `nightorder` | Tool |
| Tausch Fool→Grandmother | Grandmother in Nacht 1 ergänzt; Rationale passt | [Grandmother](https://wiki.bloodontheclocktower.com/Grandmother) |
| Bluffs Fool/Innkeeper/Tea Lady, Alternative Gambler | gültig, nicht im Spiel; Fool-Bluff beim Po unproblematisch | Fool |

**Urteil: BESTANDEN**

### bmr-17-zwei-maeuler
Verteilung nachgerechnet: 9/2/3/1 = 15, 2 Traveller.

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Traveller „aus Bad Moon Rising“ statt „empfohlen“ | behoben | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice „in seiner ersten Nacht“ | behoben | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |
| Nacht 1 | identisch mit `nightorder` | Tool |
| Lunatic als Schein-Pukka in Nacht 1: wählt ein Ziel, der Dämon sieht es | korrekt ergänzt | Lunatic, regeldetails |

**Urteil: BESTANDEN**

### bmr-17-untote-maske
Verteilung nachgerechnet: 8/3/3/1 (Godfather +1) = 15, 2 Traveller.

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Traveller „aus Bad Moon Rising“ statt „empfohlen“ | behoben | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice „in seiner ersten Nacht“ | behoben | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |
| Nacht 1 | identisch mit `nightorder` | Tool |
| Godfather-Beispiel ohne Outsider außerhalb des Spiels | behoben (Hinweis auf eine überlebte Hinrichtung; mit DA, Tea Lady, Pacifist bzw. Fool zutreffend) | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Tausch DA→Godfather, +Tinker, −Pacifist | konsistent; DA-Zeilen entfernt, Godfather in Nacht 1, Verteilungszeile korrekt | Godfather |
| Bluffs Sailor/Courtier/Pacifist | gültig, nicht im Spiel | – |
| Alternative Moonchild | regelkonform, aber für den Zombuul riskant (siehe Anmerkung) | Zombuul, [Moonchild](https://wiki.bloodontheclocktower.com/Moonchild) |

**Urteil: BESTANDEN MIT ANMERKUNGEN**
- Moonchild als Bluff des Zombuul: Wird der Zombuul hingerichtet, muss er als „Moonchild“ öffentlich jemanden wählen. In dieser Nacht greift er aber nicht an, weil sein Scheintod als Tod des Tages zählt (Zombuul-Wiki, Beispiel). Ein gewählter Guter überlebt also, und der Claim fällt auf, außer der Zombuul wählt einen Bösen oder einen Geschützten, oder der Assassin springt ein. Das ist dieselbe Fehlerklasse wie der Fool-Bluff. In `bluffs.notes` sollte das stehen, oder die Alternative wird gestrichen.

### Vorschlag für regeldetails.md
- **Zombuul-Bluffs, Erweiterung:** Der erste Scheintod des Zombuul zählt als Tod des Tages, er greift in dieser Nacht nicht an ([Zombuul](https://wiki.bloodontheclocktower.com/Zombuul), Beispiel). Darum ist neben dem Fool auch der **Moonchild**-Bluff riskant: Das öffentlich gewählte Ziel stirbt nicht, außer es ist böse oder geschützt, oder der Assassin springt ein. Der **Tinker** ist dagegen ein vom Wiki empfohlener Zombuul-Bluff ([Tinker](https://wiki.bloodontheclocktower.com/Tinker)).
- **Lunatic als Zombuul:** Er wacht nur in Nächten, in denen ein Zombuul angreifen dürfte ([Lunatic](https://wiki.bloodontheclocktower.com/Lunatic), Zombuul-Beispiel).
