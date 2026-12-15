# Prüfbericht Bad Moon Rising – 9 Spieler

## Regelprüfung

Geprüft: `python3 -m botc validate ../setups/bad-moon-rising -v` (0 Fehler, alle Warnungen begründet quittiert),
Verteilung von Hand nachgerechnet, Nacht-1-Reihenfolge mit `python3 -m botc nightorder` abgeglichen, Regelaussagen
gegen `knowledge/regeldetails.md` und die Wiki-Seiten der genannten Rollen (Stand 2026-12-15).

Basis 9 Spieler: 5 Townsfolk / 2 Outsider / 1 Minion / 1 Dämon, keine Traveller.

### bmr-09-einsteiger – DURCHGEFALLEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok | botc validate |
| Verteilung | 5/2/1/1 (tinker, goon) ✓ | Setup |
| Bluffs | chambermaid, tealady, fool (+ pacifist) ✓ | Setup |
| Nacht 1 | Minion-Info → Dämon-Info → Sailor → Courtier → Grandmother ✓ | nightorder |
| Zombuul / Mastermind / Sailor | ✓ | Wiki-Seiten der Rollen |
| Goon | Dauer fehlt („bis zur Abenddämmerung") | [Goon](https://wiki.bloodontheclocktower.com/Goon) |
| Tipp Mastermind/Zombuul | **Fehler** | siehe unten |

**Fehler:** Tipp „Mastermind und Zombuul erklären, warum Gut nach einer Hinrichtung nicht sofort gewinnt – erst bei
Nachfragen." Im Spiel verrät das die geheime Information, dass der Hingerichtete der Dämon war. Laut Wiki verkündet der
Storyteller beim Mastermind die Hinrichtung ganz normal und erklärt nicht, warum das Spiel weitergeht
([Mastermind](https://wiki.bloodontheclocktower.com/Mastermind)). Den ersten Zombuul-Tod verkündet er wie einen echten
([Zombuul](https://wiki.bloodontheclocktower.com/Zombuul)).
**Korrektur:** „Nach der Hinrichtung des Dämons (Mastermind lebt) oder dem ersten Zombuul-Tod einfach weiterspielen –
nie erklären, warum das Spiel nicht endet. Beide Rollen vor Spielbeginn allgemein erklären." Dazu den Goon-Eintrag um
„bis zur Abenddämmerung" ergänzen.

### bmr-09-doppelgaenger – DURCHGEFALLEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok | botc validate |
| Verteilung | 5/2/1/1 (moonchild, lunatic als zombuul) ✓ | Setup |
| Bluffs | sailor, tealady, exorcist (+ fool) – gut, nicht im Spiel ✓; **Begründung falsch** | siehe unten |
| Nacht 1 | Minion-Info → Lunatic → Dämon-Info → Courtier → Chambermaid ✓ | nightorder |
| Lunatic Nacht 1 | unvollständig wie in 08-wahnsinn (Anzahl Minions, kein Ziel für Lunatic-Zombuul in Nacht 1, Dämon sieht Lunatic) | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |
| Po / Assassin / Innkeeper / Moonchild | ✓ | Wiki-Seiten der Rollen |

**Fehler:** bluffs.notes: „Exorcist ist mutig, weil der Po den „Exorcist" ignorieren muss." Eine solche Regel gibt es
nicht. Ist kein Exorcist im Spiel, hat die Behauptung keinerlei Regelwirkung
([Exorcist](https://wiki.bloodontheclocktower.com/Exorcist)).
**Korrektur:** z. B. „Exorcist ist mutig: Die behaupteten Ziele müssen zu den Nächten mit und ohne Tod passen."

### bmr-09-blutbad – BESTANDEN MIT ANMERKUNGEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok (Hinweis courtier-minstrel) | botc validate |
| Verteilung | 5/2/1/1 (goon, lunatic als pukka) ✓ | Setup |
| Bluffs | sailor, tealady, professor (+ gambler) ✓ | Setup |
| Nacht 1 | Minion-Info → Lunatic → Dämon-Info → Courtier → Devil's Advocate ✓ (Lunatic-Pukka wählt in Nacht 1 – „Angriffsziel merken" passt hier) | nightorder, [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |
| Shabaloth | ab Nacht 2 zwei Kills; Storyteller kann einen in der Vornacht Gewählten zurückholen; sparsam (Wiki: ein- bis zweimal) ✓ | [Shabaloth](https://wiki.bloodontheclocktower.com/Shabaloth) |
| Devil's Advocate / Minstrel | ✓ | Wiki-Seiten der Rollen |
| Goon | Dauer fehlt | [Goon](https://wiki.bloodontheclocktower.com/Goon) |

Anmerkungen: Dämon-Info um „und den Lunatic" ergänzen; Lunatic-Minion-Anzahl = 1. Beim Goon „bis zur Abenddämmerung" ergänzen.

## Balance-Kritik

Kennzahlen: bmr-09-einsteiger z=+0,37 / P20, bmr-09-doppelgaenger z=−0,01 / P43, bmr-09-blutbad z=−0,20 / P87.

### bmr-09-einsteiger – ÜBERARBEITEN
- **Dreifach-Sieg nötig:** Zombuul (Scheintod) + Mastermind (Zusatztag) heißt: Gut muss den Dämon zweimal
  hinrichten – davon einmal als scheinbar Toten – und danach erkennen, dass am Zusatztag *nicht*
  hingerichtet werden darf. Der Tipp „erst bei Nachfragen erklären“ verschärft das. Für Einsteiger zu viel.
- **Info dünn:** Nur Grandmother und Gambler (riskant). Sailor, Courtier, Professor sind Schutz/Utility.
  Der Lint bmr-low-info-beginner (≤ 1) greift knapp nicht.
- **Böse optimal:** Zombuul-Scheintod früh, danach „toter Guter“; Mastermind spielt auf den Zusatztag.
  **Gut optimal:** Courtier auf „zombuul“, sobald das Todesmuster klar ist; Goon wird meist von Sailor
  oder Gambler gewählt und bleibt gut.
- **Tauschvorschlag:** Mastermind → Assassin (z=+0,37, P7); zusätzlich Professor → Chambermaid
  (z=+0,37, P20) für mehr Info. Beide Werte im Einsteiger-Profil.

### bmr-09-doppelgaenger – ÜBERARBEITEN (Abwechslung)
- **Wiederholung zu 08:** Po + Lunatic-als-Zombuul ist der Kern von bmr-08-wahnsinn; nur der Minion
  wechselt. Dazu hat 09 in zwei von drei Varianten einen Lunatic – viel Buchführung für „fortgeschritten“
  (08 stuft dieselbe Idee als „experte“ ein).
- **Spiel selbst ok:** Innkeeper, Chambermaid, Gambler, Courtier, Professor geben Gut genug; Assassin +
  Moonchild sorgen für Tote. Ausgewogen.
- **Tauschvorschlag:** lunatic_as: zombuul → shabaloth (z=−0,01, P43) – anderes Lunatic-Muster, sichtbare
  „Doppelkills“, die nicht eintreten. Alternative Lunatic → Goon (z=−0,01, P20) senkt die Komplexität
  unter das Fortgeschritten-Profil; Lunatic → Tinker ebenso (z=+0,37, P7) – daher nicht empfohlen.

### bmr-09-blutbad – OK MIT ANMERKUNGEN
- **Alles hängt am Courtier:** Zwei Tote pro Nacht verraten den Shabaloth sofort; ein Courtier, der Nacht 2
  überlebt, macht ihn in Nacht 3–5 betrunken und nimmt Böse bis zu sechs Kills. Stirbt der Courtier in
  Nacht 2 (~2/7 bei zufälligen Zielen), ertrinkt Gut ohne Info. Sehr schwankend.
- **Info:** nur der Gossip. Lunatic-als-Pukka stiftet zusätzliche Verwirrung – für Experte ok.
- **Böse optimal:** Shabaloth tötet laute Rollen, DA rettet sich/den Dämon vor Hinrichtung, Goon wird vom
  Shabaloth/DA gewählt und kippt böse. **Gut optimal:** Courtier verdeckt halten, Innkeeper auf sich und
  Verdächtige-Ausschluss, Minstrel-Moment nach DA-Hinrichtung.
- **Tauschvorschlag (optional):** Minstrel → Chambermaid (z=−0,39, P87) – mehr Info, weniger
  Courtier/Minstrel-Doppelung.

## Regelprüfung (Runde 2)

Geprüft: `python3 -m botc validate ../setups/bad-moon-rising -v` → 0 Fehler, 3 Warnungen (alle begründet quittiert); Diff `git show HEAD -- setups/`; Nacht-1-Listen gegen `python3 -m botc nightorder` abgeglichen (alle identisch); Verteilung von Hand nachgezählt. Unveränderte, in Runde 1 bestandene Aussagen nicht erneut geprüft.

### bmr-09-einsteiger – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5/2/1/1 (Assassin statt Mastermind) ✓ | – |
| Befund R1 (Erklär-Tipp) | behoben: „nie erklären, warum das Spiel nicht endet“ ✓; Mastermind-Reste vollständig entfernt ✓ | [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul) |
| Goon | „bis zur Abenddämmerung“, Gesinnungswechsel nur bei Abweichung ✓ | [Goon](https://wiki.bloodontheclocktower.com/Goon) |
| Chambermaid / Assassin neu | Chambermaid in Nacht 1 ✓; Assassin ab Nacht 2, nicht in first_night ✓ | [Chambermaid](https://wiki.bloodontheclocktower.com/Chambermaid), [Assassin](https://wiki.bloodontheclocktower.com/Assassin) |
| Bluffs neu | tealady, professor, pacifist + minstrel – gut, nicht im Spiel, kein Fool ✓ | – |

### bmr-09-doppelgaenger – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Befund R1 (Exorcist-Begründung) | behoben ✓ | [Exorcist](https://wiki.bloodontheclocktower.com/Exorcist) |
| lunatic_as shabaloth neu | Shabaloth handelt erst ab Nacht 2 → kein Ziel in Nacht 1 nötig ✓; Rationale angepasst ✓ | [Shabaloth](https://wiki.bloodontheclocktower.com/Shabaloth) |
| Lunatic/Dämon-Info neu | korrekt (1 Minion gezeigt, Lunatic-Token an den Po) ✓ | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |

### bmr-09-blutbad – DURCHGEFALLEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Goon, Dämon-Info, Minion-Anzahl (R1) | behoben ✓ | [Goon](https://wiki.bloodontheclocktower.com/Goon), [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |
| Lunatic Nacht 1 (lunatic_as **pukka**) | **Fehler (Rückschritt)** | siehe unten |

**Fehler:** Der neue generische Text „Lunatic - wie den Dämon wecken: auf so viele beliebige Spieler zeigen, wie Minions im
Spiel sind, und drei Bluffs zeigen (dürfen im Spiel sein).“ lässt den Lunatic-**Pukka** in Nacht 1 nicht wählen. Der Pukka
handelt aber schon in Nacht 1 ([Pukka](https://wiki.bloodontheclocktower.com/Pukka)), und der Lunatic wird wie der Dämon
behandelt; der echte Dämon erfährt seine Ziele ([Lunatic](https://wiki.bloodontheclocktower.com/Lunatic)). Ohne die Wahl
merkt der Lunatic sofort, dass etwas nicht stimmt. In Runde 1 war „Angriffsziel merken“ hier ausdrücklich richtig.
**Korrektur:** Lunatic-Zeile ergänzen: „… und drei Bluffs zeigen (dürfen im Spiel sein). Als Schein-Pukka einen Spieler wählen
lassen und markieren (keine Wirkung).“ Dämon-Info ergänzen: „… und auf den Lunatic deuten; dann auf den vom Lunatic gewählten
Spieler deuten.“ Dauerhaft besser: `night1_text` bzw. `botc nightorder` um eine Zusatzzeile erweitern, wenn `lunatic_as`
in Nacht 1 handelt (bmr: pukka).

### Vorschlag für regeldetails.md

- **Lunatic mit Nacht-1-Dämon:** Hält sich der Lunatic für einen Dämon, der in Nacht 1 handelt (Pukka), wählt er in Nacht 1
  wie dieser ein Ziel (ohne Wirkung); der echte Dämon bekommt dieses Ziel in Nacht 1 gezeigt. Bei Zombuul, Shabaloth und Po
  entfällt das. [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic), [Pukka](https://wiki.bloodontheclocktower.com/Pukka)

## Regelprüfung (Runde 3)

Geprüft: `python3 -m botc validate ../setups/bad-moon-rising -v` → 0 Fehler, 3 Warnungen (alle begründet quittiert, unverändert); Diff `git show HEAD -- setups/`. Nur die Korrektur in bmr-09-blutbad nachgeprüft, die anderen Varianten sind in diesem Commit nur in Zombuul-Text und Metriken geändert.

### bmr-09-blutbad – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Lunatic, Nacht 1 (`lunatic_as: pukka`) | behoben: „Als Schein-Pukka einen Spieler wählen lassen und markieren (keine Wirkung).“ ✓ Der Lunatic handelt wie der Dämon, für den er sich hält; der Pukka handelt schon in Nacht 1 | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic), [Pukka](https://wiki.bloodontheclocktower.com/Pukka) |
| Dämon-Info | behoben: Lunatic-Token, Lunatic-Spieler, „danach auf den vom Lunatic gewählten Spieler deuten“ ✓ | Lunatic |
| Reihenfolge | Minion-Info → Lunatic → Dämon-Info → Courtier → Devil's Advocate, identisch mit `botc nightorder` ✓ | – |
| Zombuul-Text (Diff) | betrifft nur bmr-09-einsteiger, Formulierung „nur ein tatsächlicher Tod zählt“ korrekt ✓ | [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul) |

Hinweis zur Quellenlage: Die Wiki-Seite des Lunatic beschreibt für Nacht 1 nur Minions und Bluffs und erwähnt den Pukka nicht. Die Nacht-1-Wahl folgt aus „wie der Dämon handeln, für den er sich hält“ zusammen mit der Nacht-1-Fähigkeit des Pukka. Das steht so auch in `knowledge/regeldetails.md`. Die Ableitung ist schlüssig, aber nicht wörtlich belegt.
