# Prüfbericht Bad Moon Rising – 10 Spieler

## Regelprüfung

Geprüft: `python3 -m botc validate ../setups/bad-moon-rising -v` (0 Fehler, alle Warnungen begründet quittiert),
Verteilung von Hand nachgerechnet, Nacht-1-Reihenfolge mit `python3 -m botc nightorder` abgeglichen, Regelaussagen
gegen `knowledge/regeldetails.md` und die Wiki-Seiten der genannten Rollen (Stand 2026-12-15).

Basis 10 Spieler: 7 Townsfolk / 0 Outsider / 2 Minions / 1 Dämon, keine Traveller.

### bmr-10-einsteiger – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok | botc validate |
| Verteilung | 7/0/2/1 ✓ | Setup |
| Bluffs | innkeeper, professor, fool (+ pacifist) ✓ | Setup |
| Nacht 1 | Minion-Info → Dämon-Info → Sailor → Courtier → Devil's Advocate → Grandmother → Chambermaid ✓ | nightorder |
| Po / Devil's Advocate / Mastermind / Sailor / Tea Lady | ✓ | Wiki-Seiten der Rollen |

### bmr-10-narrenschiff – BESTANDEN MIT ANMERKUNGEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok | botc validate |
| Verteilung | 7/0/2/1 ✓ | Setup |
| Bluffs | sailor, innkeeper, chambermaid (+ courtier) ✓ | Setup |
| Nacht 1 | Minion-Info → Dämon-Info → Pukka ✓ | nightorder |
| Pukka / Exorcist / Mastermind / Minstrel | ✓ | Wiki-Seiten der Rollen |
| Assassin-Beispiele | Innkeeper, Sailor nicht im Spiel | Anmerkung |

Anmerkung: Assassin-Beispiele auf die Rollen im Spiel beschränken: „… auch Nachbarn der Tea Lady und den Fool".

### bmr-10-paten-und-patienten – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok | botc validate |
| Verteilung | Basis 0 Outsider → Godfather +1: 6/1/2/1 (tinker) ✓, Angabe im watch_out stimmt | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Bluffs | chambermaid, gambler, fool (+ exorcist) ✓ | Setup |
| Nacht 1 | Minion-Info → Dämon-Info → Sailor → Courtier → Godfather → Pukka → Grandmother ✓ | nightorder |
| Godfather / Pukka / Mastermind / Innkeeper | ✓ | Wiki-Seiten der Rollen |
| Tipps | nur Storyteller-Entscheidungen ✓ | – |

## Balance-Kritik

Kennzahlen: bmr-10-einsteiger z=+0,34 / P39, bmr-10-narrenschiff z=+0,02 / P39,
bmr-10-paten-und-patienten z=−0,31 / P69.

### bmr-10-einsteiger – ÜBERARBEITEN
- **Zu viele Hinrichtungs-Fallen:** Devil's Advocate (Hingerichteter stirbt nicht) + Mastermind
  (Zusatztag) + Po (Aufladen) – drei Mechaniken, die Einsteigern das Erfolgserlebnis „Dämon gefunden“
  nehmen. Die Rationale räumt das selbst ein.
- **Gut optimal:** Vier Inforollen + Sailor/Tea Lady gegen den Dreifachkill – für Gut stark ausgestattet,
  daher z=+0,34. **Böse optimal:** Po lädt auf, DA schützt den Po vor Hinrichtung, Mastermind fängt den
  Rest ab.
- **Tauschvorschlag:** Mastermind → Assassin (DA + Assassin: z=+0,34, P14). Simpler, gleiche Balance,
  und reduziert die Mastermind-Häufung (alle drei 10er-Varianten haben ihn).

### bmr-10-narrenschiff – OK MIT ANMERKUNGEN
- **Böse optimal:** Pukka vergiftet Gambler/Gossip, Assassin trifft den Fool oder die Tea Lady trotz
  Schutz. **Gut optimal:** Exorcist sucht den Pukka, Gossip erzwingt Info, Professor holt einen
  Infogeber zurück. Ausgewogen, Spielgefühl gut.
- **Abwechslung:** Pukka + Assassin + Mastermind ist eine Neuauflage von 07-puppenspieler (Pukka +
  Mastermind, Exorcist, Gambler, Gossip, Professor) plus 08-geruechte (Pukka + Assassin).
- **Tauschvorschlag (Abwechslung):** Pukka → Shabaloth (z=−0,31, P14 – dann aber unter dem
  Fortgeschritten-Profil) oder Mastermind → Devil's Advocate (z=+0,02, P14, ebenfalls zu niedrig).
  Besser: Shabaloth in bmr-10-paten-und-patienten (s. u.) und diese Variante belassen.

### bmr-10-paten-und-patienten – ÜBERARBEITEN
- **Abnutzung ohne Info:** Einzige Inforolle ist die Grandmother (Nacht 1). Sailor, Innkeeper, Tea Lady
  und Professor verhindern Tote, der Pukka tötet nur einen pro Nacht – viele todlose Nächte, kaum
  Anhaltspunkte. Das Spiel zieht sich und wird am Ende durch Raten entschieden.
- **Godfather fast leer:** Einziger Outsider ist der Tinker; der eigene Tipp verbietet, ihn tagsüber für
  den Godfather sterben zu lassen. Ohne Tinker-Hinrichtung tötet der Godfather nie – die Heuristik
  bucht trotzdem Power 3.
- **Tauschvorschlag:** Pukka → Shabaloth (z=−0,64, P39 – Komplexität unter Experte-Profil) **oder**
  Innkeeper → Chambermaid (z=−0,64, P69) für echte Info gegen den jede Nacht wachen Pukka. Bevorzugt
  Innkeeper → Chambermaid; beide zusammen (z=−0,96, P39) wären zu böse-lastig und zu simpel.

## Regelprüfung (Runde 2)

Geprüft: `python3 -m botc validate ../setups/bad-moon-rising -v` → 0 Fehler, 3 Warnungen (alle begründet quittiert); Diff `git show HEAD -- setups/`; Nacht-1-Listen gegen `python3 -m botc nightorder` abgeglichen (alle identisch); Verteilung von Hand nachgezählt. Unveränderte, in Runde 1 bestandene Aussagen nicht erneut geprüft.

### bmr-10-einsteiger – BESTANDEN MIT ANMERKUNGEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7/0/2/1 (Devil's Advocate, Assassin) ✓ | – |
| Assassin neu | ab Nacht 2, nicht in first_night ✓; Text ✓; Mastermind-Reste entfernt ✓ | [Assassin](https://wiki.bloodontheclocktower.com/Assassin) |
| Rationale neu | ungenau | siehe unten |

Anmerkung: „Devil's Advocate rettet Böse vor der Hinrichtung“ – der Devil's Advocate wählt einen **beliebigen** lebenden
Spieler (auch gute, z. B. um Verwirrung zu stiften). Vorschlag: „Devil's Advocate bewahrt einen gewählten Spieler – meist
einen bösen – vor dem Hinrichtungstod.“ [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate)

### bmr-10-narrenschiff – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Befund R1 (Assassin-Beispiele) | behoben ✓ | [Assassin](https://wiki.bloodontheclocktower.com/Assassin) |

### bmr-10-paten-und-patienten – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Basis 7/0/2/1, Godfather +1 → 6/1/2/1 ✓ | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Chambermaid neu | Nacht 1 nach Grandmother ✓, watch_out korrekt ✓; Innkeeper-Reste (watch_out, tips, rationale) entfernt ✓ | [Chambermaid](https://wiki.bloodontheclocktower.com/Chambermaid) |
| Bluffs neu | innkeeper, gambler, fool + exorcist – gut, nicht im Spiel ✓ (Pukka → Fool zulässig) | – |

## Regelprüfung (Runde 3)

Geprüft: `python3 -m botc validate ../setups/bad-moon-rising -v` → 0 Fehler, 3 Warnungen (unverändert begründet quittiert); Diff `git show HEAD -- setups/`.

### bmr-10-einsteiger – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Rationale Devil's Advocate | behoben: „bewahrt einen gewählten Spieler – meist einen bösen – vor dem Hinrichtungstod“ ✓ | [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate) |

Stilistisch (kein Regelfehler): Nach dem Semikolon steht „Der Devil's Advocate“ großgeschrieben („… schlägt dann dreifach zu; Der Devil's …“). Besser einen Punkt setzen. Den Zeilenumbruch nach „(Überarbeitet:“ entfernt `botc fmt`.

### Beifund bmr-10-paten-und-patienten – BESTANDEN MIT ANMERKUNGEN

Ebenfalls in diesem Commit geändert: „Godfather: … überlebt der Outsider (z. B. durch den Devil's Advocate), nicht.“ Der Devil's Advocate ist hier **nicht im Spiel** (Minions: Godfather, Mastermind). Laut `regeldetails.md` dürfen Schutzbeispiele nur Rollen nennen, die im Spiel sind. Im Spiel kann nur die Tea Lady einen hingerichteten Tinker retten, und das nur, wenn beide lebenden Nachbarn gut sind ([Tea Lady](https://wiki.bloodontheclocktower.com/Tea_Lady), [Godfather](https://wiki.bloodontheclocktower.com/Godfather)).
**Korrektur:** „(z. B. durch den Devil's Advocate)“ → „(z. B. durch die Tea Lady)“.
