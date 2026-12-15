# Prüfbericht Bad Moon Rising – 18 Spieler

## Regelprüfung

`python3 -m botc validate`: 0 Fehler, 0 Warnungen; nur Hinweise (bmr-zombuul-stall, bmr-courtier-minstrel, bmr-zombuul-fool-bluff, bmr-lunatic-pukka) – keine Quittierung nötig. Kein Fool-Bluff bei Zombuul-Varianten. Verteilung, Bluffs und Nacht-1-Liste unabhängig nachgerechnet.

### bmr-18-einsteiger

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Basis 15: 9/2/3/1. Godfather −1 Outsider → Soll 10/1/3/1, Ist 10/1/3/1 ✓ | [Setup](https://wiki.bloodontheclocktower.com/Setup), [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller-Anzahl / Gesinnung | 18 − 15 = 3 ✓. 3 Traveller, `evil_max: 0`. Anmerkung: Wiki empfiehlt bei 3–5 Travellern „einen, manchmal zwei“ böse, bei wenigen meist gut. Für Einsteiger vertretbar, aber in `notes` als bewusste Abweichung kennzeichnen. | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Bluffs | Sailor, Gambler, Exorcist: alle gut, nicht im Spiel, kein Drunk/Lunatic ✓ | Charakterliste der Variante |
| Nacht 1 | deckt sich mit `python -m botc nightorder` | Werkzeug |
| Shabaloth | korrekt: ab Nacht 2 zwei Ziele; Wiederbelebung eines in der Vornacht Gewählten liegt beim Storyteller | [Shabaloth](https://wiki.bloodontheclocktower.com/Shabaloth) |
| Godfather-Info/-Kill | korrekt: Nacht 1 Outsider-Rollen; Zusatzkill nur nach Outsider-Tod am Tag, max. einer pro Nacht | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Godfather-Beispiel „z. B. Tinker“ | **FEHLER**: Tinker ist nicht im Spiel (Beispiel mit Rolle außerhalb des Beutels, regeldetails.md). Einziger Outsider hier: der Goon. Ersetzen durch „Stirbt tagsüber ein Outsider (hier nur der Goon) …“. | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Goon | korrekt | [Goon](https://wiki.bloodontheclocktower.com/Goon) |
| Minion-/Dämon-Info, Mastermind, Assassin, Devil's Advocate | korrekt (DA: lebender Spieler, nicht derselbe wie letzte Nacht; wacht auch in Nacht 1) | [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate), regeldetails.md |
| Exil | korrekt: ≥ Hälfte aller Spieler inkl. Tote, Fähigkeiten wirken nicht | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice-Hinweis | Anmerkung: „wacht in Nacht 1 auf“ ist ungenau – er wacht in der **ersten Nacht nach seinem Eintritt** (Traveller können später einsteigen). Text auf „in seiner ersten Nacht“ ändern. | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |

**Urteil: DURCHGEFALLEN**

- watch_out Godfather: „z. B. Tinker“ streichen/ersetzen („hier nur der Goon“).
- Traveller-Gesinnung: Abweichung von Wiki-Richtwert (3 Traveller, 0 böse) in notes begründen; Apprentice-Formulierung.

### bmr-18-giftiger-pate

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Basis 15: 9/2/3/1. Godfather −1 Outsider → Soll 10/1/3/1, Ist 10/1/3/1 ✓ | [Setup](https://wiki.bloodontheclocktower.com/Setup), [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller-Anzahl / Gesinnung | 18 − 15 = 3 ✓. 3 Traveller, `evil_max: 1` als Richtwert – deckt sich mit Wiki („einer, manchmal zwei“); kein harter Deckel | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Bluffs | Innkeeper, Courtier, Exorcist: alle gut, nicht im Spiel, kein Drunk/Lunatic ✓ | Charakterliste der Variante |
| Nacht 1 | deckt sich mit `python -m botc nightorder` | Werkzeug |
| Pukka | korrekt: vergiftet ab Nacht 1, Vorgänger stirbt in der nächsten Nacht | [Pukka](https://wiki.bloodontheclocktower.com/Pukka) |
| Godfather-Info/-Kill | korrekt: Nacht 1 Outsider-Rollen; Zusatzkill nur nach Outsider-Tod am Tag, max. einer pro Nacht | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Godfather-Beispiel „z. B. Tinker“ | **FEHLER**: Tinker ist nicht im Spiel (Beispiel mit Rolle außerhalb des Beutels, regeldetails.md). Einziger Outsider hier: der Goon. Ersetzen durch „Stirbt tagsüber ein Outsider (hier nur der Goon) …“. | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Goon | korrekt | [Goon](https://wiki.bloodontheclocktower.com/Goon) |
| Minion-/Dämon-Info, Mastermind, Assassin, Devil's Advocate | korrekt (DA: lebender Spieler, nicht derselbe wie letzte Nacht; wacht auch in Nacht 1) | [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate), regeldetails.md |
| Exil | korrekt: ≥ Hälfte aller Spieler inkl. Tote, Fähigkeiten wirken nicht | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Traveller-Pool „empfohlen“ | Anmerkung: Die Wiki-Seite nennt Apprentice, Matron, Judge, Bishop, Voudon nur als **BMR-Traveller**, eine Empfehlungsliste gibt es dort nur für TB. „Alle fünf empfohlenen Traveller“ → „Alle fünf Traveller aus Bad Moon Rising“. | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice-Hinweis | Anmerkung: „wacht in Nacht 1 auf“ ist ungenau – er wacht in der **ersten Nacht nach seinem Eintritt** (Traveller können später einsteigen). Text auf „in seiner ersten Nacht“ ändern. | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |

**Urteil: DURCHGEFALLEN**

- watch_out Godfather: „z. B. Tinker“ streichen/ersetzen („hier nur der Goon“).
- „empfohlenen“ umformulieren; Apprentice-Formulierung.

### bmr-18-wahnsinnige-ladung

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Basis 15: 9/2/3/1. kein Modifikator → Soll 9/2/3/1, Ist 9/2/3/1 ✓ | [Setup](https://wiki.bloodontheclocktower.com/Setup), [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller-Anzahl / Gesinnung | 18 − 15 = 3 ✓. 3 Traveller, `evil_max: 1` als Richtwert – deckt sich mit Wiki („einer, manchmal zwei“); kein harter Deckel | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Bluffs | Innkeeper, Professor, Courtier; Alt. Grandmother: alle gut, nicht im Spiel, kein Drunk/Lunatic ✓ | Charakterliste der Variante |
| Nacht 1 | deckt sich mit `python -m botc nightorder` | Werkzeug |
| Lunatic | korrekt: Minions-Hinweis auf so viele beliebige Spieler wie Minions, 3 Bluffs (dürfen im Spiel sein); Dämon sieht Lunatic-Token und dessen Ziele; Ziele ohne Wirkung. Abweichender Dämon (`lunatic_as`) ist laut Wiki erlaubt. | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |
| Po | korrekt: ab Nacht 2; nach „niemand“ drei Ziele | [Po](https://wiki.bloodontheclocktower.com/Po) |
| Goon | korrekt | [Goon](https://wiki.bloodontheclocktower.com/Goon) |
| Minion-/Dämon-Info, Mastermind, Assassin, Devil's Advocate | korrekt (DA: lebender Spieler, nicht derselbe wie letzte Nacht; wacht auch in Nacht 1) | [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate), regeldetails.md |
| Exil | korrekt: ≥ Hälfte aller Spieler inkl. Tote, Fähigkeiten wirken nicht | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Traveller-Pool „empfohlen“ | Anmerkung: Die Wiki-Seite nennt Apprentice, Matron, Judge, Bishop, Voudon nur als **BMR-Traveller**, eine Empfehlungsliste gibt es dort nur für TB. „Alle fünf empfohlenen Traveller“ → „Alle fünf Traveller aus Bad Moon Rising“. | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice-Hinweis | Anmerkung: „wacht in Nacht 1 auf“ ist ungenau – er wacht in der **ersten Nacht nach seinem Eintritt** (Traveller können später einsteigen). Text auf „in seiner ersten Nacht“ ändern. | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |

**Urteil: BESTANDEN MIT ANMERKUNGEN**

- „empfohlenen“ umformulieren; Apprentice-Formulierung.

## Balance-Kritik

Kennzahlen: `python3 -m botc score`, gerechnet gegen die 15er-Eichung (Traveller gehen nicht ein).

### bmr-18-einsteiger (z = +0,35, P37)
- **Böse optimal:** Der Shabaloth tötet ab Nacht 2 je zwei Spieler, bevorzugt Chambermaid und Gossip. Der Devil's Advocate rettet hingerichtete Minions. Wird der Goon bei Tag hingerichtet, tötet der Godfather zusätzlich. Bluffs: Sailor passt, Gambler auch. Der Exorcist-Bluff ist schwach, weil trotz „Blockade“ weiter zwei Leute sterben.
- **Gut optimal:** Grandmother, Chambermaid und Gossip ohne Gambler, dazu Tea Lady, Fool, Innkeeper, Pacifist und Professor gegen zwei Kills pro Nacht. Ausgeglichen; z passt.
- **Einsteiger-Last:** Dass der Shabaloth Getötete wieder ausspeit, und dass der Goon die Gesinnung wechselt (wählt der Devil's Advocate ihn, wird der Goon böse), ist für Neulinge schwer zu durchschauen. Vertretbar, aber in die `tips` aufnehmen.
- **Fast gleiches Gerüst wie 18-F:** Beide haben Godfather, Assassin und Devil's Advocate, als einzigen Outsider den Goon und 10 Townsfolk. Rollenabstand etwa 0,33, also knapp über der Grenze von 0,3.
- **Urteil: OK MIT ANMERKUNGEN.**

### bmr-18-giftiger-pate – Giftiger Pate (z = −0,03, P37)
- **Profil:** Die Komplexität P37 ist identisch mit der Einsteiger-Variante. Spürbar „fortgeschritten“ ist nur der Pukka.
- **Böse optimal:** Der Pukka vergiftet in Nacht 1 die Grandmother, danach die Chambermaid. Der Godfather tötet nach einer Goon-Hinrichtung. Bluffs: Innkeeper passt zum Pukka (ein Geschützter überlebt das Gift), Courtier ebenfalls. Der Exorcist-Bluff funktioniert hier gut, weil der vorher Vergiftete trotz Exorcist stirbt.
- **Gut optimal:** Mit allen vier Inforollen und viel Schutz (Tea Lady, Fool, Sailor, Pacifist, Professor) gewinnt Gut den Infokrieg gegen das Gift über Mehrheiten. Ich sehe das Setup eher leicht gut-lastig.
- **Abwechslung:** Bei 18 gibt es keinen Mastermind, in 18-E und 18-F stehen dieselben Minions.
- **Urteil: OK MIT ANMERKUNGEN.** `devilsadvocate → mastermind` ergibt z = −0,03 (unverändert) und P63. Damit unterscheidet sich die Variante deutlich von 18-E und passt ins Profil „fortgeschritten“.

### bmr-18-wahnsinnige-ladung – Wahnsinnige Ladung (z = −0,28, P84)
- **Böse optimal:** Der Po lädt auf; die Bluffs Innkeeper (erklärt die ruhige Nacht), Professor und Courtier passen sehr gut. Wählt der Po den Goon, ist er betrunken, der Goon wird böse und die Ladung ist verschenkt. Das ist ein echtes Risiko für Böse.
- **Gut optimal:** Gossip, Chambermaid, Gambler und Exorcist, aber weder Grandmother noch Innkeeper noch Professor. Dagegen stehen Fool, Sailor, Tea Lady und Pacifist. Ausgeglichen bis leicht böse; z passt.
- **Wiederholung:** „Lunatic hält sich für den Shabaloth, echter Po“ gab es schon in 16-F. Die Tarnung ist schwach (siehe 16-F).
- **Urteil: OK MIT ANMERKUNGEN.** `lunatic_as: shabaloth → zombuul` (z und P unverändert): Die ruhigen Nächte von Po und „Zombuul“ decken sich.

## Regelprüfung (Runde 2)

Geprüft: Commit 7302a65 (`git show HEAD -- setups/`). `python3 -m botc validate ../setups/bad-moon-rising -v`: 0 Fehler, 0 Warnungen, nur Hinweise, keine Quittierung nötig. Die `first_night`-Listen aller Varianten stimmen wortgleich mit `python3 -m botc nightorder` überein. Basis bei 15+ Spielern ohne Traveller: 9 Townsfolk / 2 Outsider / 3 Minions / 1 Dämon; Traveller = Spieler − 15; Godfather ±1 Outsider. Kein empfohlener Bluff und keine Alternative ist im Spiel.
In dieser Runde neu gelesen: [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul) (der erste Scheintod setzt den Marker „heute gestorben“, also greift der Zombuul in dieser Nacht nicht an), [Tinker](https://wiki.bloodontheclocktower.com/Tinker) (der Wiki-Tipp empfiehlt Minions und dem Zombuul ausdrücklich den Tinker-Bluff) und [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) (laut dem Zombuul-Beispiel wacht ein Lunatic, der sich für den Zombuul hält, „nicht oft“ auf). Goon, Godfather, Moonchild und Travellers sind schon in `knowledge/regeldetails.md` belegt.

### bmr-18-einsteiger
Verteilung nachgerechnet: 10/1/3/1 (Godfather −1) = 15, 3 Traveller.

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Godfather-Beispiel ohne Outsider außerhalb des Spiels | behoben (Hinweis auf eine überlebte Hinrichtung; mit DA, Tea Lady, Pacifist bzw. Fool zutreffend) | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Apprentice „in seiner ersten Nacht“ | behoben | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |
| `evil_max: 0` begründet | ja, als bewusste Einsteiger-Entscheidung mit Wiki-Richtwert | Travellers |
| Nacht 1 | identisch mit `nightorder` | Tool |
| Alternative Tinker | gültig, Notiz zutreffend | Tinker |

**Urteil: BESTANDEN**

### bmr-18-giftiger-pate
Verteilung nachgerechnet: 10/1/3/1 (Godfather −1) = 15, 3 Traveller.

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Godfather-Beispiel ohne Outsider außerhalb des Spiels | behoben (Hinweis auf eine überlebte Hinrichtung; mit DA, Tea Lady, Pacifist bzw. Fool zutreffend) | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller „aus Bad Moon Rising“ statt „empfohlen“ | behoben | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice „in seiner ersten Nacht“ | behoben | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |
| Nacht 1 | identisch mit `nightorder` | Tool |
| Tausch DA→Mastermind | DA-Zeilen in Nacht 1 und `watch_out` entfernt, Mastermind-Text korrekt | [Mastermind](https://wiki.bloodontheclocktower.com/Mastermind) |
| Alternative Tinker | gültig | Tinker |

**Urteil: BESTANDEN**
- Optional: Mastermind-Link in `sources` ergänzen (kein Regelfehler).

### bmr-18-wahnsinnige-ladung
Verteilung nachgerechnet: 9/2/3/1 = 15, 3 Traveller.

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Traveller „aus Bad Moon Rising“ statt „empfohlen“ | behoben | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice „in seiner ersten Nacht“ | behoben | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |
| Nacht 1 | identisch mit `nightorder` | Tool |
| `lunatic_as: zombuul` | zulässig, Rationale angepasst, kein Ziel in Nacht 1 | Lunatic |

**Urteil: BESTANDEN MIT ANMERKUNGEN**
- Lunatic als Zombuul: Laut dem Lunatic-Wiki (Zombuul-Beispiel) wacht er nur in Nächten, in denen auch ein Zombuul angreifen dürfte, also nach Tagen ohne Tod. Die Notiz „wird wie der Dämon geweckt“ sollte das ergänzen, sonst merkt der Lunatic, dass etwas nicht stimmt.

### Vorschlag für regeldetails.md
- **Zombuul-Bluffs, Erweiterung:** Der erste Scheintod des Zombuul zählt als Tod des Tages, er greift in dieser Nacht nicht an ([Zombuul](https://wiki.bloodontheclocktower.com/Zombuul), Beispiel). Darum ist neben dem Fool auch der **Moonchild**-Bluff riskant: Das öffentlich gewählte Ziel stirbt nicht, außer es ist böse oder geschützt, oder der Assassin springt ein. Der **Tinker** ist dagegen ein vom Wiki empfohlener Zombuul-Bluff ([Tinker](https://wiki.bloodontheclocktower.com/Tinker)).
- **Lunatic als Zombuul:** Er wacht nur in Nächten, in denen ein Zombuul angreifen dürfte ([Lunatic](https://wiki.bloodontheclocktower.com/Lunatic), Zombuul-Beispiel).
