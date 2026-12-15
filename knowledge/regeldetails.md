# Regeldetails, die KI-Entwürfe häufig falsch machen

Jeder Punkt ist gegen das offizielle Wiki geprüft (Link). Der `setup-designer` liest diese Datei vor
jedem Entwurf; der `regel-pruefer` ergänzt sie, wenn er einen neuen typischen Fehler findet.

## Trouble Brewing
- **Mayor:** Würde er nachts sterben, kann **stattdessen** ein anderer Spieler sterben – der Mayor
  überlebt dann (nicht: zwei Tote). Siegbedingung: drei Lebende und keine Hinrichtung an diesem Tag.
  [Wiki](https://wiki.bloodontheclocktower.com/Mayor)
- **Scarlet Woman:** Gezählt wird **unmittelbar vor** dem Tod des Dämons: Leben dann mindestens fünf
  Spieler (Traveller zählen nicht), wird sie zum Dämon – auch wenn danach nur noch vier leben.
  [Wiki](https://wiki.bloodontheclocktower.com/Scarlet_Woman)
- **Virgin + Spy:** Nominiert der Spy die Virgin, darf er als Townsfolk registrieren – dann wird **er**
  hingerichtet und wirkt dabei gut. Die Virgin „enttarnt“ ihn also nicht.
  [Wiki](https://wiki.bloodontheclocktower.com/Virgin), [Spy](https://wiki.bloodontheclocktower.com/Spy)
- **Spy/Recluse registrieren** nur als Typ/Gesinnung, sie erhalten keine Fähigkeit. Der Recluse kann als
  böse, Minion oder Dämon registrieren – relevant für Empath, Fortune Teller, Chef, Investigator,
  Undertaker, Ravenkeeper, Slayer; **nicht** für die Washerwoman (Townsfolk).
  [Recluse](https://wiki.bloodontheclocktower.com/Recluse)
- **Spy und Fortune Teller:** Der Spy registriert nie als Dämon und beeinflusst den Fortune Teller daher
  nicht. Ein falsches Ja kommt nur vom Recluse oder vom Red Herring. Für Chef/Empath kann der Spy als gut,
  für Washerwoman als Townsfolk, für Librarian als Outsider registrieren.
  [Spy](https://wiki.bloodontheclocktower.com/Spy), [Fortune Teller](https://wiki.bloodontheclocktower.com/Fortune_Teller)
- **Librarian bei 0 Outsidern:** zeigt die 0 – außer er ist vergiftet/betrunken oder der Spy registriert als Outsider.
- **Drunk:** Seine Fähigkeit wirkt **nie** – ein Drunk-Slayer scheitert immer (auch auf den Dämon) und
  verrät nichts über sein Ziel; ein Drunk-Monk schützt nie. Nur seine Infos sind beliebig.
  [Drunk](https://wiki.bloodontheclocktower.com/Drunk)
- **Poisoner:** Das Giftziel wählt der Poisoner-**Spieler**. Storyteller-Tipps dürfen nicht so klingen, als
  steuere der Storyteller das Gift. [Poisoner](https://wiki.bloodontheclocktower.com/Poisoner)
- **Soldier:** nur vor dem **Dämon** sicher; Hinrichtung tötet ihn. Vergiftet/als Drunk ungeschützt –
  Gift selbst tötet nie. [Wiki](https://wiki.bloodontheclocktower.com/Soldier)
- **Slayer:** Ein vergifteter oder betrunkener Slayer verbraucht seine Fähigkeit trotzdem.
  [Wiki](https://wiki.bloodontheclocktower.com/Slayer)
- **Undertaker:** wacht nur in Nächten auf, vor denen jemand **hingerichtet** wurde – nicht jede Nacht.
  [Wiki](https://wiki.bloodontheclocktower.com/Undertaker)
- **Monk:** kann sich nicht selbst schützen, wacht ab Nacht 2.
- **Imp-Starpass:** Tötet sich der Imp selbst, wird ein lebender Minion zum Imp – **ohne** Bedingung an die
  Zahl der Lebenden. Nur wenn mehrere Minions leben, greift die Scarlet Woman bei ≥5 Lebenden zuerst.
  [Imp](https://wiki.bloodontheclocktower.com/Imp)
- Registrierungshinweise (Recluse/Spy) nur für Rollen nennen, die tatsächlich im Spiel sind.
- **Saint:** Ein vergifteter Saint verliert bei Hinrichtung **nicht** für Gut.
- **Nacht 1 (TB):** Minion-Info → Dämon-Info → Poisoner → Washerwoman → Librarian → Investigator →
  Chef → Empath → Fortune Teller → Butler → Spy. Gerüst immer mit `python -m botc nightorder` erzeugen.

## Allgemein
- Minion- und Dämon-Info (inkl. drei Bluffs) erst ab **7 Spielern**; bei 5–6 Spielern kennen sich
  Böse nicht und der Dämon bekommt keine Bluffs. [Wiki – Setup](https://wiki.bloodontheclocktower.com/Setup)
- Bluffs: nur gute Rollen, nicht im Spiel, nicht Drunk/Lunatic; die Scheinrolle des Drunk nicht als Bluff.
- Storyteller-Notizen beschreiben Regeln und Leitung – Spielertaktik (z. B. „der Imp wird X meiden“) gehört in
  `bluffs.notes` oder `rationale`.
- Zählangaben („sechs Inforollen“) immer nachzählen.
- Tipps für den Storyteller dürfen nur steuern, was der Storyteller entscheidet (nicht die Ziele von Spielern).
