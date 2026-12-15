# Prüfbericht Bad Moon Rising – 7 Spieler

## Regelprüfung

Geprüft: `python3 -m botc validate ../setups/bad-moon-rising -v` (0 Fehler, alle Warnungen begründet quittiert),
Verteilung von Hand nachgerechnet, Nacht-1-Reihenfolge mit `python3 -m botc nightorder` abgeglichen, Regelaussagen
gegen `knowledge/regeldetails.md` und die Wiki-Seiten der genannten Rollen (Stand 2026-12-15).

Basis 7 Spieler: 5 Townsfolk / 0 Outsider / 1 Minion / 1 Dämon, keine Traveller. Minion-/Dämon-Info mit 3 Bluffs.

### bmr-07-einsteiger – BESTANDEN MIT ANMERKUNGEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok (nur Hinweis courtier-minstrel) | botc validate |
| Verteilung | 5/0/1/1 ✓ | Setup |
| Bluffs | gambler, professor, tealady (+ pacifist) – gut, nicht im Spiel ✓ | Setup |
| Nacht 1 | Minion-Info → Dämon-Info → Courtier → Grandmother → Chambermaid ✓ | nightorder |
| Zombuul | ✓ | [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul) |
| Courtier | einmal, wählt eine Rolle, 3 Nächte + 3 Tage betrunken ✓ | [Courtier](https://wiki.bloodontheclocktower.com/Courtier) |
| Minstrel | Minion stirbt durch Hinrichtung → alle anderen außer Travellern bis zur Abenddämmerung des nächsten Tages betrunken ✓ | [Minstrel](https://wiki.bloodontheclocktower.com/Minstrel) |
| Assassin | einmal ab Nacht 2, tötet auch Geschützte ✓ | [Assassin](https://wiki.bloodontheclocktower.com/Assassin) |
| Assassin-Beispiele | nennt Tea Lady, Innkeeper, Sailor – nicht im Spiel | Anmerkung |

Anmerkung: „auch geschützte Spieler (Tea Lady, Innkeeper, Sailor, Fool)" – im Spiel ist davon nur der Fool. Wie bei
Registrierungshinweisen nur Rollen im Spiel nennen: „… auch den Fool, der sonst seinen ersten Tod überlebt."

### bmr-07-patenonkel – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok | botc validate |
| Verteilung | Basis 0 Outsider → Godfather nur +1 möglich: 4/1/1/1 (tinker) ✓, Angabe im watch_out stimmt | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Bluffs | innkeeper, gambler, fool (+ chambermaid) ✓ | Setup |
| Nacht 1 | Minion-Info → Dämon-Info → Sailor → Courtier → Godfather ✓ (Po wacht nicht) | nightorder, [Po](https://wiki.bloodontheclocktower.com/Po) |
| Godfather | Outsider-Info in Nacht 1; nur tagsüber gestorbene Outsider, höchstens ein Kill pro Nacht ✓ | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Po | niemand gewählt → nächste Nacht drei ✓ | [Po](https://wiki.bloodontheclocktower.com/Po) |
| Sailor | Ziel lebend, Storyteller entscheidet, nüchtern unsterblich ✓ | [Sailor](https://wiki.bloodontheclocktower.com/Sailor) |
| Tea Lady | ✓ | [Tea Lady](https://wiki.bloodontheclocktower.com/Tea_Lady) |
| Tipps | betreffen nur Storyteller-Entscheidungen (Tinker-Tod, Verkündung) ✓ | – |

### bmr-07-puppenspieler – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok | botc validate |
| Verteilung | 5/0/1/1 ✓ | Setup |
| Bluffs | sailor, tealady, fool (+ chambermaid) ✓ | Setup |
| Nacht 1 | Minion-Info → Dämon-Info → Pukka ✓ | nightorder |
| Pukka | ✓ | [Pukka](https://wiki.bloodontheclocktower.com/Pukka) |
| Exorcist | ab Nacht 2, anderer Spieler als zuvor; Dämon erfährt Exorcist und wacht nicht ✓ | [Exorcist](https://wiki.bloodontheclocktower.com/Exorcist) |
| Innkeeper | ab Nacht 2, zwei Spieler sterben nicht, einer bis zur Abenddämmerung betrunken ✓ | [Innkeeper](https://wiki.bloodontheclocktower.com/Innkeeper) |
| Gossip | wahre öffentliche Aussage → nachts stirbt ein Spieler, Storyteller wählt ✓ | [Gossip](https://wiki.bloodontheclocktower.com/Gossip) |
| Mastermind | ✓ | [Mastermind](https://wiki.bloodontheclocktower.com/Mastermind) |

## Balance-Kritik

Kennzahlen: bmr-07-einsteiger z=+0,41 / P25, bmr-07-patenonkel z=+0,06 / P55, bmr-07-puppenspieler z=+0,58 / P81.

### bmr-07-einsteiger – OK MIT ANMERKUNGEN
- **Böse optimal:** Zombuul claimt Professor oder Gambler (schwer zu widerlegen), sucht den Scheintod an
  Tag 1/2. Der Assassin nimmt in Nacht 2/3 die Chambermaid oder den Grandmother-Enkel heraus.
- **Gut optimal:** Grandmother bestätigt ein Paar, die Chambermaid sieht den Zombuul in todlosen Nächten
  und den Assassin bis zu dessen Einsatz. Der Courtier kann ab Nacht 2 blind „Zombuul“ wählen – das
  Muster (Tote nur nach Tagen ohne Tod) verrät den Dämonentyp früh; ein betrunkener Zombuul stirbt bei
  Hinrichtung endgültig. Das ist ein sehr starker, einsteigerfreundlicher Hebel.
- **Leicht gut-lastig**, für Einsteiger angemessen. Der Minstrel ist bei nur einem Minion ein Einmal-
  Effekt nach der Assassin-Hinrichtung – fast Leerlauf. Courtier + Minstrel zusammen ist hier mehr als
  nötig (Lint +0,5).
- **Bluff-Hinweis:** Tea Lady ist für den Zombuul brauchbar; Fool fehlt hier zum Glück (vgl. 06/08).
- Optional: Minstrel → Sailor (z=+0,58, P25) – mehr Schutz, weniger Courtier/Minstrel-Häufung im Block.

### bmr-07-patenonkel – ÜBERARBEITEN
- **Null Informationsrollen:** Sailor, Courtier, Minstrel, Tea Lady – keine davon liefert Info. Gut kann
  den Po nur über Claims und Todesmuster finden. Die Heuristik wertet Schutz/Utility gleich hoch wie Info
  (und die Tea Lady als Info) und landet daher bei z=+0,06 – im Spiel ist das böse-lastig.
- **Böse optimal:** Po lädt in Nacht 2 auf und schlägt in Nacht 3 dreifach zu: 7 → (Hinrichtung) 6 →
  (Hinrichtung) 5 → Dreifachkill → 2–3 Lebende. Sailor und Tea-Lady-Nachbarn bremsen das, aber ohne Info
  weiß Gut nicht, wen es hinrichten soll. Der Godfather bekommt seinen Zusatzkill nur, wenn Gut den
  Tinker hinrichtet oder der Storyteller ihn tagsüber sterben lässt.
- **Gut optimal:** Courtier auf „Po“ ab Nacht 2/3 – die ausbleibenden Tode verraten das Aufladen nicht
  eindeutig, der Courtier muss also raten. Minstrel greift nur nach Godfather-Hinrichtung.
- **Tauschvorschlag:** Minstrel → Chambermaid (z=−0,11, P55; der Po wacht jede Nacht, auch beim Aufladen,
  die Chambermaid kann ihn sehen). Alternative Minstrel → Grandmother (z=−0,46, P25 – Komplexität am
  unteren Rand für „fortgeschritten“). Bevorzugt Chambermaid.

### bmr-07-puppenspieler – OK MIT ANMERKUNGEN
- **Böse optimal:** Pukka vergiftet Gambler oder Gossip früh, Mastermind sichert die Dämon-Hinrichtung ab.
  Der Pukka erfährt den Exorcist, sobald dieser ihn trifft, und kann ihn gezielt vergiften.
- **Gut optimal:** Gossip-Aussagen („X ist der Pukka“) erzeugen bei Wahrheit einen Zusatztod – bei 7
  Spielern ein starkes, aber teures Werkzeug. Gambler rät mit Risiko, Exorcist + Innkeeper erzeugen
  todlose Nächte, die Gut aber nicht eindeutig zuordnen kann.
- **Mehrdeutigkeit als Feature:** Innkeeper, Exorcist und Pukka-Gift produzieren alle „keine Tode“ –
  das ist für Experten reizvoll. z=+0,58 wirkt zu gut-lastig: Gossip- und Gambler-Tode schaden in
  7er-Runden eher Gut, die Heuristik verbucht sie fast nur positiv (Gambler-Risiko 1, Gossip 0).
- Keine Änderung nötig; für Experte passt es. Hinweis: Mastermind ist im Block 7× vertreten (s. Block-Bericht).

## Regelprüfung (Runde 2)

Geprüft: `python3 -m botc validate ../setups/bad-moon-rising -v` → 0 Fehler, 3 Warnungen (alle begründet quittiert); Diff `git show HEAD -- setups/`; Nacht-1-Listen gegen `python3 -m botc nightorder` abgeglichen (alle identisch); Verteilung von Hand nachgezählt. Unveränderte, in Runde 1 bestandene Aussagen nicht erneut geprüft.

### bmr-07-einsteiger – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Befund R1 (Assassin-Beispiele) | behoben: „auch Spieler, die sonst geschützt wären“ ✓ | [Assassin](https://wiki.bloodontheclocktower.com/Assassin) |

### bmr-07-patenonkel – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Basis 5/0/1/1, Godfather +1 → 4/1/1/1 ✓ (watch_out-Angabe stimmt weiter) | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Chambermaid neu | Nacht 1 nach Godfather ✓, Text korrekt ✓ | [Chambermaid](https://wiki.bloodontheclocktower.com/Chambermaid) |
| Bluffs | innkeeper, gambler, fool + minstrel – gut, nicht im Spiel ✓; „Minstrel als passive Alternative“ ✓ | – |

### bmr-07-puppenspieler – BESTANDEN (unverändert bis auf Metriken)
