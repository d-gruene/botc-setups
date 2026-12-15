# Prüfbericht Bad Moon Rising – 6 Spieler

## Regelprüfung

Geprüft: `python3 -m botc validate ../setups/bad-moon-rising -v` (0 Fehler, alle Warnungen begründet quittiert),
Verteilung von Hand nachgerechnet, Nacht-1-Reihenfolge mit `python3 -m botc nightorder` abgeglichen, Regelaussagen
gegen `knowledge/regeldetails.md` und die Wiki-Seiten der genannten Rollen (Stand 2026-12-15).

Basis 6 Spieler (Teensyville): 3 Townsfolk / 1 Outsider / 1 Minion / 1 Dämon, keine Traveller.

### bmr-06-einsteiger – BESTANDEN MIT ANMERKUNGEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok (Warnung `bmr-small-count` ehrlich quittiert) | botc validate |
| Verteilung | 3/1/1/1 (chambermaid, grandmother, professor / tinker / devilsadvocate / zombuul) ✓ | Setup |
| Teensyville | keine Minion-/Dämon-Info, keine Bluffs, Bluffliste leer ✓ | regeldetails.md |
| Nacht 1 | Devil's Advocate → Grandmother → Chambermaid ✓ (Zombuul wacht nicht) | nightorder, [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul) |
| Zombuul | Kill nur nach Tag ohne Tod, Scheintod, registriert als tot ✓ | [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul) |
| Devil's Advocate | lebender Spieler, nicht derselbe wie zuvor, schützt nur vor Tod durch Hinrichtung ✓ | [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate) |
| Professor | einmal, ab Nacht 2, toter Spieler, nur Townsfolk wird wiederbelebt ✓ | [Professor](https://wiki.bloodontheclocktower.com/Professor) |
| Grandmother | guter Spieler + Rolle; stirbt nur bei Dämon-Kill des Enkels ✓ | [Grandmother](https://wiki.bloodontheclocktower.com/Grandmother) |
| Chambermaid | zwei andere Lebende, zählt Wecken durch eigene Fähigkeit ✓ | [Chambermaid](https://wiki.bloodontheclocktower.com/Chambermaid) |
| Tipp Zombuul | ungenau | siehe unten |

Anmerkung: Tipp „Tage ohne Hinrichtung sind gegen den Zombuul gefährlich – das ruhig vorher erklären." Maßgeblich
ist ein Tag ohne **Tod** (auch der Tinker kann tagsüber sterben), und Spielstrategie zu erklären ist keine Leitungsaufgabe.
Korrektur: „Der Zombuul tötet nur nach Tagen ohne Tod – bei der Regelerklärung erwähnen." oder Tipp streichen.

### bmr-06-giftiger-tee – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok (Warnung `bmr-small-count` quittiert) | botc validate |
| Verteilung | 3/1/1/1 (grandmother, tealady, pacifist / moonchild / mastermind / pukka) ✓ | Setup |
| Teensyville | keine Info, keine Bluffs; Pukka wacht trotzdem in Nacht 1 ✓ | regeldetails.md, [Pukka](https://wiki.bloodontheclocktower.com/Pukka) |
| Nacht 1 | Pukka → Grandmother ✓ | nightorder |
| Pukka | vergiftet ab Nacht 1, Vorvergifteter stirbt in der nächsten Nacht, Nacht 1 ohne Tod ✓ | [Pukka](https://wiki.bloodontheclocktower.com/Pukka) |
| Tea Lady | beide lebenden Nachbarn gut → können nicht sterben (auch nicht durch Hinrichtung) ✓ | [Tea Lady](https://wiki.bloodontheclocktower.com/Tea_Lady) |
| Pacifist | Storyteller entscheidet, nur Hinrichtung guter Spieler ✓ | [Pacifist](https://wiki.bloodontheclocktower.com/Pacifist) |
| Moonchild | öffentliche Wahl, gutes Ziel stirbt nachts, Geschützte nicht ✓ | [Moonchild](https://wiki.bloodontheclocktower.com/Moonchild) |
| Mastermind | Zusatztag, gut hingerichtet → Böse, böse/niemand → Gut ✓ | [Mastermind](https://wiki.bloodontheclocktower.com/Mastermind) |

## Balance-Kritik

Kennzahlen (`python -m botc score`): bmr-06-einsteiger z=+0,34 / P4, bmr-06-giftiger-tee z=−0,04 / P42.
Vorbemerkung: Teensyville ohne Minion-/Dämon-Info – Minion und Dämon kennen sich nicht. Das schwächt
beide Minions hier deutlich und wird von der Heuristik nicht erfasst.

### bmr-06-einsteiger – OK MIT ANMERKUNGEN
- **Böse optimal:** Der Zombuul claimt eine Rolle ohne Nacht-Info, lässt sich an Tag 1/2 hinrichten
  (Scheintod) und gilt danach als toter Guter. Der Devil's Advocate kennt den Dämon nicht und schützt
  daher sich selbst (jede zweite Nacht möglich). Jede DA-Rettung bedeutet „heute niemand gestorben“ –
  der Zombuul tötet in derselben Nacht. Diese Synergie ist der stärkste Zug von Böse.
- **Gut optimal:** Bei 6 Spielern ist der Full-Claim an Tag 1 üblich; die Grandmother bestätigt ein Paar,
  die Chambermaid findet den jede Nacht wachen DA (der Zombuul wacht nur nach todlosen Tagen). Tägliche
  Hinrichtungen stellen den Zombuul kalt; der Professor gleicht einen Fehlgriff aus. Gut gewinnt, wenn
  es versteht, dass ein „toter“ Spieler erneut hingerichtet werden muss.
- **Schwachstelle Einsteiger:** Den Zombuul ein zweites Mal – als scheinbar Toten – hinzurichten, ist
  für neue Spieler der Knackpunkt. Ohne Hinweis des Storytellers kippt das Spiel spät zu Böse.
- **Bluff-Hinweis prüfen:** Der Fool als Zombuul-Bluff ist kontraproduktiv – der Scheintod wird als Tod
  verkündet, ein „Fool“, der bei der ersten Hinrichtung stirbt, ist sofort entlarvt. Besser Pacifist,
  Courtier oder Minstrel nennen.
- **Spielbar trotz bmr-small-count?** Ja – wenig Tote pro Nacht, viel Info pro Kopf; die Quittierung
  ist tragfähig. Tausch nicht nötig (DA → Assassin: z=+0,34 unverändert, aber weniger Stillstand-Synergie –
  optional, falls Testrunden zäh werden).

### bmr-06-giftiger-tee – ÜBERARBEITEN
- **Info-Armut:** Einzige echte Info ist die Grandmother in Nacht 1 – und der Pukka kann sie in Nacht 1
  vergiften. Tea Lady und Pacifist liefern nichts, Moonchild ist reines Risiko. Gut hat bis Tag 2
  praktisch nur Claims; die Dämonsuche ist Münzwurf. Die Heuristik zählt die Tea Lady als Info (+1) und
  hält das Setup deshalb fälschlich für ausgeglichen.
- **Böse optimal:** Der Pukka vergiftet blind (keine Info), tötet zeitversetzt; Tea Lady und Pacifist
  bremsen das Sterben, Gut kann aber die gewonnenen Tage mangels Info kaum nutzen. Der Mastermind kennt
  den Dämon nicht und kann am Zusatztag nur raten – fast wirkungslos, solange Gut weiß, dass „niemand
  hinrichten“ gewinnt.
- **Gut optimal:** Full-Claim, Pacifist-Schutz für riskante Hinrichtungen nutzen, Grandmother-Paar als
  sicheren Kern. Mehr gibt es nicht – das Spiel zieht sich mit wenig Entscheidungsgrundlage.
- **Spielspaß:** Für „fortgeschritten“ zu passiv: Drei von vier guten Rollen tun nachts nichts.
- **Tauschvorschlag:** Pacifist → Chambermaid (z=−0,04, P42 – Zahl unverändert, aber echte Info: der
  Pukka wacht jede Nacht und ist für sie sichtbar, der Mastermind nie) **oder** Pacifist → Exorcist
  (z=+0,34, P42; Exorcist auf den Pukka verhindert Gift und Tod). Bevorzugt Chambermaid. (Tea Lady →
  Chambermaid ergäbe z=−0,42, P70 – zu wenig Schutz.)
- **Spielbar trotz bmr-small-count?** Nur mit Info-Tausch; in der jetzigen Form ist die Quittierung
  („viele Schutzrollen“) kein Argument, denn Schutz ohne Info verlängert nur das Raten.

## Regelprüfung (Runde 2)

Geprüft: `python3 -m botc validate ../setups/bad-moon-rising -v` → 0 Fehler, 3 Warnungen (alle begründet quittiert); Diff `git show HEAD -- setups/`; Nacht-1-Listen gegen `python3 -m botc nightorder` abgeglichen (alle identisch); Verteilung von Hand nachgezählt. Unveränderte, in Runde 1 bestandene Aussagen nicht erneut geprüft.

### bmr-06-einsteiger – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 3/1/1/1, 0 Traveller = Basis 6 ✓ | data/rules/player-counts.yaml |
| Befund R1 (Zombuul-Tipp) | behoben: „vor Spielbeginn allgemein erklären …, aber nie im Spiel kommentieren“ ✓ | [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul) |
| bluffs.notes neu | Pacifist/Minstrel ohne nächtliche Info ✓; Fool-Ausschluss korrekt begründet ✓ | [Pacifist](https://wiki.bloodontheclocktower.com/Pacifist), [Minstrel](https://wiki.bloodontheclocktower.com/Minstrel) |
| Warnung bmr-small-count | ehrlich quittiert ✓ | botc validate |

### bmr-06-giftiger-tee – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 3/1/1/1 (grandmother, chambermaid, tealady / moonchild / mastermind / pukka) ✓ | – |
| Chambermaid neu | wacht jede Nacht inkl. Nacht 1, zwei lebende andere Spieler, zählt nur Wecken durch eigene Fähigkeit ✓; Reihenfolge Pukka → Grandmother → Chambermaid ✓ | [Chambermaid](https://wiki.bloodontheclocktower.com/Chambermaid) |
| Mastermind-Tipp neu | „nie erklären, warum“ ✓ | [Mastermind](https://wiki.bloodontheclocktower.com/Mastermind) |
| Pacifist-Reste | vollständig entfernt (watch_out, tips, rationale) ✓ | Diff |
| Quittierung | jetzt eigene, ehrliche Begründung statt YAML-Anker ✓ | – |
