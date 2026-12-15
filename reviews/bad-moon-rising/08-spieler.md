# Prüfbericht Bad Moon Rising – 8 Spieler

## Regelprüfung

Geprüft: `python3 -m botc validate ../setups/bad-moon-rising -v` (0 Fehler, alle Warnungen begründet quittiert),
Verteilung von Hand nachgerechnet, Nacht-1-Reihenfolge mit `python3 -m botc nightorder` abgeglichen, Regelaussagen
gegen `knowledge/regeldetails.md` und die Wiki-Seiten der genannten Rollen (Stand 2026-12-15).

Basis 8 Spieler: 5 Townsfolk / 1 Outsider / 1 Minion / 1 Dämon, keine Traveller.

### bmr-08-almanach – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok; P-BALANCE ehrlich quittiert (offizielle Almanach-Empfehlung, Hinweis `bmr-recommended-first` bestätigt) | botc validate |
| Verteilung | Godfather +1: 4/2/1/1 (tinker, moonchild) ✓, watch_out-Angabe stimmt | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
| Bluffs | courtier, professor, fool (+ tealady) ✓ | Setup |
| Nacht 1 | Minion-Info → Dämon-Info → Godfather → Grandmother → Chambermaid ✓ | nightorder |
| Godfather / Zombuul / Moonchild | ✓ | Wiki-Seiten der Rollen |
| Gambler | ab Nacht 2, falsch geraten → stirbt ✓ | [Gambler](https://wiki.bloodontheclocktower.com/Gambler) |
| Moonchild-Tipp | Zeit lassen und beraten erlaubt ✓ (Wiki: innerhalb von ein, zwei Minuten) | [Moonchild](https://wiki.bloodontheclocktower.com/Moonchild) |

### bmr-08-giftige-geruechte – BESTANDEN MIT ANMERKUNGEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok (Hinweis courtier-minstrel) | botc validate |
| Verteilung | 5/1/1/1 (goon) ✓ | Setup |
| Bluffs | sailor, innkeeper, chambermaid (+ fool) ✓ | Setup |
| Nacht 1 | Minion-Info → Dämon-Info → Courtier → Pukka → Grandmother ✓ | nightorder |
| Pukka / Assassin / Minstrel / Gossip | ✓ | Wiki-Seiten der Rollen |
| Goon | Dauer fehlt | [Goon](https://wiki.bloodontheclocktower.com/Goon) |
| Assassin-Beispiele | Tea Lady, Innkeeper, Sailor, Fool – keiner im Spiel | Anmerkung |
| Rationale | ungenau | siehe unten |

Anmerkungen:
1. Goon: „ist betrunken" → „ist bis zur Abenddämmerung betrunken" (Wiki: drunk until dusk).
2. Assassin-Beispiele auf Rollen im Spiel beschränken (hier keine) oder streichen.
3. Rationale: „der Goon wechselt die Seite" – er übernimmt die Gesinnung des Wählenden, wechselt also nur, wenn diese
   abweicht. „die Gossip kann Infos erzwingen" – die Gossip erzeugt Tode bei wahren Aussagen, keine Infos.
   Vorschlag: „die Gossip kann mit wahren Aussagen Tode auslösen und daraus Schlüsse ziehen."

### bmr-08-wahnsinn – BESTANDEN MIT ANMERKUNGEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok | botc validate |
| Verteilung | 5/1/1/1 (lunatic, lunatic_as zombuul) ✓ | Setup |
| Bluffs | innkeeper, courtier, gambler (+ exorcist) ✓ | Setup |
| Nacht 1 (Reihenfolge) | Minion-Info → Lunatic → Dämon-Info → Sailor → Grandmother → Chambermaid ✓ | nightorder |
| Lunatic Nacht 1 | Text unvollständig | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |
| Po / Mastermind / Sailor / Tea Lady / Chambermaid | ✓ | Wiki-Seiten der Rollen |

Anmerkungen (Lunatic, Wiki „How to Run"):
1. Der Lunatic bekommt **so viele** Spieler als Minions gezeigt, wie Minions im Spiel sind (hier 1) – nicht „beliebige Spieler".
2. „sein Angriffsziel merken" passt nicht zu einem Lunatic-Zombuul in Nacht 1: Der Zombuul handelt in Nacht 1 nicht.
3. Dämon-Info: Der echte Dämon bekommt in Nacht 1 zusätzlich das Lunatic-Token gezeigt und den Lunatic gezeigt
   („Dämon erfährt seine Minions, den Lunatic und drei Bluffs"). In watch_out steht es richtig, in first_night fehlt es.
(1–3 kommen aus `night1_text` in `data/scripts/bad-moon-rising/script.yaml` → dort korrigieren, siehe Vorschlag.)

## Balance-Kritik

Kennzahlen: bmr-08-almanach z=−1,99 / P14 (P-BALANCE quittiert), bmr-08-giftige-geruechte z=−0,04 / P61,
bmr-08-wahnsinn z=−0,21 / P61.

### bmr-08-almanach – OK MIT ANMERKUNGEN (Begründung nur teilweise tragfähig)
- **Böse optimal:** Zombuul und Godfather decken sich gegenseitig ab: Stirbt tagsüber niemand, tötet der
  Zombuul; stirbt tagsüber ein Outsider (Tinker, hingerichtetes Moonchild), tötet der Godfather – und
  das Moonchild nimmt ggf. noch einen Guten mit. Böse muss nur Moonchild-/Tinker-Hinrichtungen provozieren.
- **Gut optimal:** Vier Inforollen (Grandmother, Chambermaid, Gambler, Gossip) – mehr Info als jede andere
  Variante im Block. Die Chambermaid sieht den Godfather nur in Kill-Nächten, den Zombuul nur nach
  todlosen Tagen; Gut sollte Outsider-Claims früh offenlegen, um sie nicht hinzurichten.
- **Zur Quittierung:** Dass das Setup offiziell für erstmalige *Storyteller* empfohlen ist, ist ein
  Argument für die Leitbarkeit, nicht für Ausgewogenheit. Die Behauptung „Tinker/Moonchild zu streng“
  trägt allein nicht: Gegenrechnung in einer Kopie (Moonchild-Risiko 2→1, Tea-Lady-Info 1→0,
  Godfather-Power 3→2, neu geeicht) ergibt immer noch z=−1,41 – außerhalb des Einsteiger-Profils. Der
  Hauptgrund ist der Godfather samt Outsider-Verschiebung, nicht Tinker/Moonchild.
- **Urteil:** Spielbar und als offizieller Anker wertvoll, aber eher böse-lastig. Die Begründung sollte
  ehrlicher lauten: „offizieller Almanach-Anker, bewusst leicht böse-lastig; leitbar statt ausgewogen“ –
  und der Storyteller-Tipp ergänzt werden, den Tinker früh nicht nachts sterben zu lassen.
- **Bluff-Hinweis falsch begründet:** „Fool erklärt einen überlebten Tod“ – der Zombuul überlebt nie
  sichtbar, sein Scheintod wird als Tod verkündet. Ein Fool-Claim entlarvt ihn bei der ersten Hinrichtung.
  Fool durch Tea Lady oder Pacifist ersetzen.

### bmr-08-giftige-geruechte – OK MIT ANMERKUNGEN
- **Goon kippt nur nach Böse:** Keine gute Rolle in diesem Beutel wählt nachts einen Spieler (Courtier
  wählt eine Rolle, Professor nur Tote, Gossip agiert tagsüber). Den Goon wählen nur Pukka oder Assassin –
  er wird praktisch sicher böse. Die Rationale („macht das Wählen gefährlich“) gilt nur für Böse.
- **Info dünn:** Grandmother (Nacht 1, vergiftbar) und Gossip. Courtier muss blind raten.
- **Böse optimal:** Pukka vergiftet Grandmother in Nacht 1, Assassin nimmt den Gossip; Goon als dritter
  Böser. **Gut optimal:** Gossip-Aussagen über Verdächtige, Courtier auf „pukka“, Minstrel nach
  Assassin-Hinrichtung.
- **Tauschvorschlag:** Minstrel → Chambermaid (z=−0,21, P61) – bringt Info und einen guten Goon-Wähler;
  oder Minstrel → Innkeeper (z=+0,14, P61) – Schutz und ebenfalls Goon-Wähler. Beide entschärfen
  zugleich die Courtier/Minstrel-Häufung.

### bmr-08-wahnsinn – OK MIT ANMERKUNGEN
- **Böse optimal:** Po lädt hinter dem „Zombuul“-Lunatic auf; Gut sucht nach einem Zombuul-Muster, das es
  nie gibt. Mastermind sichert ab.
- **Gut optimal:** Grandmother + Chambermaid (Po wacht jede Nacht) + Sailor/Tea Lady/Fool gegen den
  Dreifachkill. Ausgewogen; Schutz trifft hier auf einen Mehrfachtöter, das passt.
- **Lunatic als Zombuul ist die schwächste Wahl:** Der Lunatic-Zombuul „tötet“ nur nach todlosen Tagen,
  also selten – er liefert wenig falsche Spur, merkt aber schnell, dass seine Ziele nicht sterben.
  Lunatic als Shabaloth oder Pukka erzeugt sichtbareres Fehlverhalten.
- **Wiederholung:** Fast derselbe Kern (Po + Lunatic-als-Zombuul) steht in bmr-09-doppelgaenger – siehe
  09-Bericht; dort sollte getauscht werden, nicht hier.

## Regelprüfung (Runde 2)

Geprüft: `python3 -m botc validate ../setups/bad-moon-rising -v` → 0 Fehler, 3 Warnungen (alle begründet quittiert); Diff `git show HEAD -- setups/`; Nacht-1-Listen gegen `python3 -m botc nightorder` abgeglichen (alle identisch); Verteilung von Hand nachgezählt. Unveränderte, in Runde 1 bestandene Aussagen nicht erneut geprüft.

### bmr-08-almanach – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Bluffs neu | courtier, professor, tealady + pacifist – gut, nicht im Spiel ✓; Fool-Bluff entfernt mit korrekter Begründung ✓ | regeldetails (Zombuul-Fool) |
| P-BALANCE | Begründung jetzt ehrlich (Leitbarkeit statt Ausgewogenheit, bleibt böse-lastig) ✓ | botc validate |

### bmr-08-giftige-geruechte – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 5/1/1/1 ✓ | – |
| Befunde R1 (Goon-Dauer, Assassin-Beispiele, Rationale Goon/Gossip) | alle behoben ✓ | [Goon](https://wiki.bloodontheclocktower.com/Goon), [Gossip](https://wiki.bloodontheclocktower.com/Gossip) |
| Innkeeper neu | ab Nacht 2 (nicht in first_night) ✓; zwei Spieler können nicht sterben, einer betrunken bis Abenddämmerung ✓; schützt auch vor Pukka-Tod ✓ | [Innkeeper](https://wiki.bloodontheclocktower.com/Innkeeper), [Pukka](https://wiki.bloodontheclocktower.com/Pukka) |
| Bluffs neu | sailor, tealady, chambermaid + fool – gut, nicht im Spiel ✓ (Pukka, kein Zombuul → Fool zulässig) | – |

### bmr-08-wahnsinn – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Lunatic Nacht 1 neu | so viele Spieler wie Minions (hier 1) ✓, drei Bluffs, dürfen im Spiel sein ✓; kein Angriffsziel (Lunatic-Zombuul handelt in Nacht 1 nicht) ✓ | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic), [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul) |
| Dämon-Info neu | Lunatic-Token zeigen und auf den Lunatic deuten ✓ | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |
