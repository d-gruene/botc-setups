# Prüfbericht Bad Moon Rising – 19 Spieler

## Regelprüfung

`python3 -m botc validate`: 0 Fehler, 0 Warnungen; nur Hinweise (bmr-zombuul-stall, bmr-courtier-minstrel, bmr-zombuul-fool-bluff, bmr-lunatic-pukka) – keine Quittierung nötig. Kein Fool-Bluff bei Zombuul-Varianten. Verteilung, Bluffs und Nacht-1-Liste unabhängig nachgerechnet.

### bmr-19-einsteiger

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Basis 15: 9/2/3/1. Godfather −1 Outsider → Soll 10/1/3/1, Ist 10/1/3/1 ✓ | [Setup](https://wiki.bloodontheclocktower.com/Setup), [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller-Anzahl / Gesinnung | 19 − 15 = 4 ✓. 4 Traveller, `evil_max: 0`. Anmerkung: Wiki empfiehlt bei 3–5 Travellern „einen, manchmal zwei“ böse, bei wenigen meist gut. Für Einsteiger vertretbar, aber in `notes` als bewusste Abweichung kennzeichnen. | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Traveller-Pool | Anmerkung: Pool [Apprentice, Matron, Judge, Bishop] bei 4 Travellern erzwingt den Bishop, den die eigenen notes als grundlegend verändernd bezeichnen – bewusst so benennen. | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Bluffs | Sailor, Courtier, Exorcist: alle gut, nicht im Spiel, kein Drunk/Lunatic ✓ | Charakterliste der Variante |
| Nacht 1 | deckt sich mit `python -m botc nightorder` | Werkzeug |
| Zombuul | korrekt (Kill nur nach Tag ohne Tod, Scheintod). Optional ergänzen: Devil's Advocate kann den als tot registrierenden Zombuul nicht wählen. | [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul), [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate) |
| Godfather-Info/-Kill | korrekt: Nacht 1 Outsider-Rollen; Zusatzkill nur nach Outsider-Tod am Tag, max. einer pro Nacht | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Godfather-Beispiel „z. B. Tinker“ | **FEHLER**: Tinker ist nicht im Spiel (Beispiel mit Rolle außerhalb des Beutels, regeldetails.md). Einziger Outsider hier: der Goon. Ersetzen durch „Stirbt tagsüber ein Outsider (hier nur der Goon) …“. | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Goon | korrekt | [Goon](https://wiki.bloodontheclocktower.com/Goon) |
| Minion-/Dämon-Info, Mastermind, Assassin, Devil's Advocate | korrekt (DA: lebender Spieler, nicht derselbe wie letzte Nacht; wacht auch in Nacht 1) | [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate), regeldetails.md |
| Exil | korrekt: ≥ Hälfte aller Spieler inkl. Tote, Fähigkeiten wirken nicht | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice-Hinweis | Anmerkung: „wacht in Nacht 1 auf“ ist ungenau – er wacht in der **ersten Nacht nach seinem Eintritt** (Traveller können später einsteigen). Text auf „in seiner ersten Nacht“ ändern. | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |

**Urteil: DURCHGEFALLEN**

- watch_out Godfather: „z. B. Tinker“ streichen/ersetzen („hier nur der Goon“).
- Traveller-Gesinnung (4 Traveller, 0 böse) als bewusste Abweichung begründen; Apprentice-Formulierung.

### bmr-19-doppelter-po

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Basis 15: 9/2/3/1. kein Modifikator → Soll 9/2/3/1, Ist 9/2/3/1 ✓ | [Setup](https://wiki.bloodontheclocktower.com/Setup), [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller-Anzahl / Gesinnung | 19 − 15 = 4 ✓. 4 Traveller, `evil_max: 1` als Richtwert – deckt sich mit Wiki („einer, manchmal zwei“); kein harter Deckel | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Bluffs | Fool, Innkeeper, Chambermaid; Alt. Minstrel: alle gut, nicht im Spiel, kein Drunk/Lunatic ✓ | Charakterliste der Variante |
| Nacht 1 | deckt sich mit `python -m botc nightorder` | Werkzeug |
| Lunatic | korrekt: Minions-Hinweis auf so viele beliebige Spieler wie Minions, 3 Bluffs (dürfen im Spiel sein); Dämon sieht Lunatic-Token und dessen Ziele; Ziele ohne Wirkung. Abweichender Dämon (`lunatic_as`) ist laut Wiki erlaubt. | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |
| Rationale „Gut sieht zwei Po-Muster, nur eines tötet“ | Anmerkung, sachlich schief: Die Ziele des Lunatic haben keine Wirkung und sind nicht öffentlich – Gut sieht nur die echten Po-Tode, höchstens die Behauptungen des Lunatic. Umformulieren, z. B. „Der Lunatic glaubt, der Po zu sein, und verhält sich entsprechend; nur der echte Po tötet.“ | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |
| Po | korrekt: ab Nacht 2; nach „niemand“ drei Ziele | [Po](https://wiki.bloodontheclocktower.com/Po) |
| Goon | korrekt | [Goon](https://wiki.bloodontheclocktower.com/Goon) |
| Minion-/Dämon-Info, Mastermind, Assassin, Devil's Advocate | korrekt (DA: lebender Spieler, nicht derselbe wie letzte Nacht; wacht auch in Nacht 1) | [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate), regeldetails.md |
| Exil | korrekt: ≥ Hälfte aller Spieler inkl. Tote, Fähigkeiten wirken nicht | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Traveller-Pool „empfohlen“ | Anmerkung: Die Wiki-Seite nennt Apprentice, Matron, Judge, Bishop, Voudon nur als **BMR-Traveller**, eine Empfehlungsliste gibt es dort nur für TB. „Alle fünf empfohlenen Traveller“ → „Alle fünf Traveller aus Bad Moon Rising“. | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice-Hinweis | Anmerkung: „wacht in Nacht 1 auf“ ist ungenau – er wacht in der **ersten Nacht nach seinem Eintritt** (Traveller können später einsteigen). Text auf „in seiner ersten Nacht“ ändern. | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |

**Urteil: BESTANDEN MIT ANMERKUNGEN**

- Rationale-Satz zum „zweiten Po-Muster“ korrigieren; „empfohlenen“ umformulieren; Apprentice-Formulierung.

### bmr-19-schlachthaus

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Basis 15: 9/2/3/1. kein Modifikator → Soll 9/2/3/1, Ist 9/2/3/1 ✓ | [Setup](https://wiki.bloodontheclocktower.com/Setup), [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Traveller-Anzahl / Gesinnung | 19 − 15 = 4 ✓. 4 Traveller, `evil_max: 1` als Richtwert – deckt sich mit Wiki („einer, manchmal zwei“); kein harter Deckel | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Bluffs | Innkeeper, Professor, Grandmother; Alt. Minstrel: alle gut, nicht im Spiel, kein Drunk/Lunatic ✓ | Charakterliste der Variante |
| Nacht 1 | deckt sich mit `python -m botc nightorder` | Werkzeug |
| Lunatic | korrekt: Minions-Hinweis auf so viele beliebige Spieler wie Minions, 3 Bluffs (dürfen im Spiel sein); Dämon sieht Lunatic-Token und dessen Ziele; Ziele ohne Wirkung. Abweichender Dämon (`lunatic_as`) ist laut Wiki erlaubt. | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |
| Shabaloth | korrekt: ab Nacht 2 zwei Ziele; Wiederbelebung eines in der Vornacht Gewählten liegt beim Storyteller | [Shabaloth](https://wiki.bloodontheclocktower.com/Shabaloth) |
| Goon | korrekt | [Goon](https://wiki.bloodontheclocktower.com/Goon) |
| Minion-/Dämon-Info, Mastermind, Assassin, Devil's Advocate | korrekt (DA: lebender Spieler, nicht derselbe wie letzte Nacht; wacht auch in Nacht 1) | [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate), regeldetails.md |
| Exil | korrekt: ≥ Hälfte aller Spieler inkl. Tote, Fähigkeiten wirken nicht | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Traveller-Pool „empfohlen“ | Anmerkung: Die Wiki-Seite nennt Apprentice, Matron, Judge, Bishop, Voudon nur als **BMR-Traveller**, eine Empfehlungsliste gibt es dort nur für TB. „Alle fünf empfohlenen Traveller“ → „Alle fünf Traveller aus Bad Moon Rising“. | [Travellers](https://wiki.bloodontheclocktower.com/Travellers) |
| Apprentice-Hinweis | Anmerkung: „wacht in Nacht 1 auf“ ist ungenau – er wacht in der **ersten Nacht nach seinem Eintritt** (Traveller können später einsteigen). Text auf „in seiner ersten Nacht“ ändern. | [Apprentice](https://wiki.bloodontheclocktower.com/Apprentice) |

**Urteil: BESTANDEN MIT ANMERKUNGEN**

- „empfohlenen“ umformulieren; Apprentice-Formulierung.

## Balance-Kritik

Kennzahlen: `python3 -m botc score`, gerechnet gegen die 15er-Eichung (Traveller gehen nicht ein).

### bmr-19-einsteiger (z = +0,22, P37)
- **Traveller-Widerspruch:** Die Notiz verspricht „zuerst Apprentice, Matron oder Judge“. Vier Traveller brauchen aber vier verschiedene Rollen, also ist Bishop zwingend dabei; der Pool nennt ihn auch. Für Einsteiger entweder ausdrücklich einfache Traveller aus anderen Editionen erlauben oder die Notiz ehrlich formulieren.
- **Böse optimal:** Ohne Devil's Advocate richtet Gut täglich hin, und der Zombuul tötet fast nie. Böse lebt von Godfather-Kills nach Goon-Hinrichtungen, dem Assassin und Tagen ohne Tod durch Tea Lady, Fool oder Pacifist. Bluffs: Sailor und Courtier sind gut. Den Exorcist-Bluff entlarvt die Chambermaid (der Zombuul wacht nicht jede Nacht).
- **Gut optimal:** Alle vier Inforollen sind dabei; Gut wird den Zombuul finden. Bei 15 Kernspielern, Zombuul-Scheintod und Mastermind-Tag dauert das Spiel aber 10 Tage oder mehr. Das ist für Einsteiger zu lang und zäh.
- **Einsteiger-Verwirrung:** Wie in 16-E kommen Zombuul-Scheintod, Mastermind und Goon zusammen.
- **Urteil: OK MIT ANMERKUNGEN.** `mastermind → devilsadvocate` ergibt z = +0,22 und P16 (im Profil). Gerettete Hinrichtungen geben dem Zombuul Kills, das Spiel wird kürzer, und der Mastermind-Tag fällt weg. Zusätzlich die Traveller-Notiz korrigieren.

### bmr-19-doppelter-po – Doppelter Po (z = −0,03, P63)
- **Böse optimal:** Der echte Po spiegelt den Lunatic, der sich ebenfalls für einen Po hält: Lädt der Lunatic auf, lädt auch der Po auf und tötet dann drei Spieler „passend“. Gut richtet den Lunatic als Dämon hin, und das Spiel läuft weiter. Dazu kommen Devil's Advocate und Mastermind. Ein starkes Setup für Böse, eher böse-lastig als −0,03.
- **Gut optimal:** Weder Chambermaid noch Innkeeper noch Fool. Info liefern Grandmother, Gambler, Gossip und Exorcist. Die Antwort sind Exorcist oder Courtier auf dem echten Po; die Grandmother liefert einen sicheren Guten.
- **Bluffs:** Fool und Innkeeper passen. Den Chambermaid-Bluff halte ich für schlecht: Bei vielen nächtlich wachen Rollen (Exorcist, Courtier, Sailor, Gambler, Gossip, Professor, Lunatic, Devil's Advocate) widersprechen die erfundenen Zahlen schnell echten Claims. Besser `chambermaid ↔ minstrel` (Alternative zur Empfehlung machen).
- **Urteil: OK MIT ANMERKUNGEN.**

### bmr-19-schlachthaus – Schlachthaus (z = −0,28, P84)
- **Böse optimal:** Zwei Shabaloth-Kills pro Nacht plus Assassin gegen Tea Lady, Sailor, Fool, Pacifist und Exorcist, ohne Innkeeper und ohne Professor. Die tödlichste Variante bei 19. Der Professor-Bluff ist hervorragend, weil ausgespiene Tote als „Wiederbelebung“ erklärbar sind. Innkeeper und Grandmother passen ebenfalls.
- **Gut optimal:** Chambermaid, Gossip, Gambler und Exorcist; der Exorcist auf dem Shabaloth ist der Schlüssel. Die Lunatic-Tarnung als „Po“ ist schwach: Bei Lade-Nächten sterben trotzdem zwei Spieler, und der Lunatic merkt es schnell.
- **Gerüst fast gleich wie 19-F:** Lunatic als Po, Goon, Devil's Advocate, Assassin und Mastermind; nur der Dämon und zwei Townsfolk unterscheiden sich (Abstand etwa 0,33).
- **Urteil: ÜBERARBEITEN.** `mastermind → godfather` (+1 Outsider: `tinker`), dafür `pacifist` raus. Ergebnis: z = −1,30, P63, im Experten-Profil, keine Ketten-Warnung (kein Moonchild). Es entsteht ein echtes „Schlachthaus“ mit Godfather-Kills nach Hinrichtungen von Goon oder Tinker. Wem das zu böse ist: Alternativ nur `lunatic_as: po → zombuul` ändern, um sich wenigstens vom „Doppelten Po“ abzusetzen.
