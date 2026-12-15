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
