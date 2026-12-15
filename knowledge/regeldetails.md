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
- **Virgin:** Die **erste** Nominierung verbraucht die Fähigkeit – egal, wer nominiert. Nur wenn der
  Nominierende ein Townsfolk ist (oder der Spy als Townsfolk registriert), wird er sofort hingerichtet.
  [Virgin](https://wiki.bloodontheclocktower.com/Virgin)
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

## Bad Moon Rising
- **Zombuul:** tötet nachts (ab Nacht 2) nur, wenn an diesem Tag niemand gestorben ist – eine Hinrichtung
  eines Lebenden zählt als Tod. Beim ersten Tod wird er als tot verkündet, lebt aber weiter und registriert
  als tot (u. a. kein lebender Nachbar für die Tea Lady). Stirbt er vergiftet/betrunken, gewinnt Gut.
  [Zombuul](https://wiki.bloodontheclocktower.com/Zombuul)
- **Moonchild:** Wählt öffentlich, kurz nachdem es von seinem Tod erfährt; ist das Ziel gut, stirbt es
  **in der Nacht**, nicht sofort. Böses Ziel: nichts passiert. Geschützte Spieler (Sailor, Fool, Tea Lady,
  Innkeeper) sterben nicht. [Moonchild](https://wiki.bloodontheclocktower.com/Moonchild)
- **Godfather:** lernt in Nacht 1 die Outsider-Rollen im Spiel. Zusatzkill nur, wenn ein Outsider **tagsüber**
  gestorben ist (auch z. B. ein Tinker), höchstens einer pro Nacht; nachts gestorbene Outsider zählen nicht.
  [Godfather](https://wiki.bloodontheclocktower.com/Godfather)
- **Pukka:** wacht schon in Nacht 1 und vergiftet; in Nacht 1 stirbt niemand. Der zuvor Vergiftete stirbt in
  der nächsten Nacht. Exorcist auf dem Pukka: keine neue Vergiftung, aber der zuvor Vergiftete stirbt
  **trotzdem**. Tea Lady und Innkeeper können vor dem Pukka-Tod schützen. [Pukka](https://wiki.bloodontheclocktower.com/Pukka)
- **Lunatic:** wird in Nacht 1 wie der Dämon geweckt: so viele beliebige Spieler als „Minions“, wie Minions im
  Spiel sind, dazu drei Bluffs – diese dürfen sogar im Spiel sein. Der echte Dämon sieht in Nacht 1 den
  Lunatic-Token und erfährt, wer der Lunatic ist (nicht dessen Bluffs); danach jede Nacht dessen Ziele. Die
  Ziele des Lunatic haben keine Wirkung. [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic)
- **Mastermind:** Wird der Dämon hingerichtet, gibt es einen weiteren Tag. Wird dann ein guter Spieler
  hingerichtet, gewinnt Böse; wird ein böser oder **niemand** hingerichtet, gewinnt Gut. Nur wenn der
  Mastermind lebt. [Mastermind](https://wiki.bloodontheclocktower.com/Mastermind)

- **Zombuul (Ergänzung):** Nur ein **tatsächlicher** Tod zählt – überlebt der Hingerichtete (Devil's Advocate,
  Pacifist, Fool, Tea Lady), darf der Zombuul in der Nacht töten.
- **Godfather + Devil's Advocate:** Überlebt ein hingerichteter Outsider durch den Devil's Advocate, tötet der
  Godfather nicht. Beispiele für Outsider-Tode nur mit Outsidern nennen, die im Spiel sind.
- **Po:** Nacht 1 und eine Nacht, in der der Exorcist ihn blockiert, zählen nicht als „niemanden gewählt“.
- **Assassin gegen Goon:** Der Goon stirbt und wird böse; ist der Assassin betrunken, stirbt der Goon nicht,
  wird aber trotzdem böse.
- **Lunatic in Nacht 1:** Hält er sich für einen Dämon ohne Nacht-1-Aktion (Zombuul, Po, Shabaloth), wählt er
  kein Ziel. Hält er sich für den Pukka, wählt er schon in Nacht 1 ein Ziel (ohne Wirkung), und der echte Dämon
  bekommt dieses Ziel in der Dämon-Info gezeigt.
- **Goon:** Der erste Spieler, der ihn nachts mit seiner Fähigkeit wählt, ist bis zur Abenddämmerung betrunken;
  der Goon übernimmt dessen Gesinnung (wechselt also nur bei abweichender Gesinnung).
  [Goon](https://wiki.bloodontheclocktower.com/Goon)
- **Tea Lady:** Ihre geschützten Nachbarn sterben auch durch Hinrichtung nicht; nur der Assassin tötet sie.
  [Tea Lady](https://wiki.bloodontheclocktower.com/Tea_Lady)
- **Storyteller verrät nichts:** Nie erklären, warum ein Spiel weitergeht oder jemand überlebt (Mastermind,
  Zombuul, Sailor, Devil's Advocate, Pacifist, Fool).
- **Lunatic als Schein-Zombuul:** nur in Nächten wecken, in denen ein Zombuul angreifen dürfte (nach Tagen ohne Tod).
- **Bluffs gegen den eigenen Dämon:** Ein Zombuul darf nicht den Fool bluffen – sein Scheintod wird als Tod
  verkündet und entlarvt den Claim. Auch ein Moonchild-Bluff passt nicht (die öffentliche Wahl nach dem
  Scheintod hätte keine Wirkung).
- Schutzbeispiele (z. B. beim Assassin) nur mit Rollen nennen, die im Spiel sind.

## Traveller (16–20 Spieler)
- Anzahl = Spieler − 15; die Rolle wählt der Spieler, die Gesinnung der Storyteller.
- „Etwa ein Drittel böse“ ist eine Häufigkeit über viele Spiele, keine harte Obergrenze.
- Exil ist keine Hinrichtung; nötig ist mindestens die Hälfte **aller** Spieler (Tote eingeschlossen);
  Fähigkeiten wirken nicht auf ein Exil.
- Traveller zählen bei der Scarlet-Woman-Grenze (≥5 Lebende) **nicht** mit.
- Bureaucrat und Thief wachen jede Nacht auf, auch in Nacht 1.
  [Travellers](https://wiki.bloodontheclocktower.com/Travellers)
- Ein Saint-Bluff schreckt nur ab – er schützt nicht vor Hinrichtung.
- Eine offizielle Empfehlungsliste für Traveller gibt das Wiki nur für Trouble Brewing; für Bad Moon Rising
  sind Apprentice, Matron, Judge, Bishop, Voudon „die Traveller der Edition“.
- Gesinnung laut Wiki: ein Traveller fast immer gut, bei 3–5 Travellern „einen, manchmal zwei“ böse –
  `evil_max: 0` ab drei Travellern begründen.
- Der Apprentice wacht in **seiner** ersten Nacht (Traveller können später einsteigen).
- Der Devil's Advocate kann den Zombuul nicht wählen, solange dieser als tot registriert.
- Die Ziele des Lunatic sind nicht öffentlich und wirken nicht; `lunatic_as` darf ein anderer Dämon sein.

## Allgemein
- Minion- und Dämon-Info (inkl. drei Bluffs) erst ab **7 Spielern**; bei 5–6 Spielern kennen sich
  Böse nicht und der Dämon bekommt keine Bluffs. [Wiki – Setup](https://wiki.bloodontheclocktower.com/Setup)
- Bluffs: nur gute Rollen, nicht im Spiel, nicht Drunk/Lunatic; die Scheinrolle des Drunk nicht als Bluff.
- Storyteller-Notizen beschreiben Regeln und Leitung – Spielertaktik (z. B. „der Imp wird X meiden“) gehört in
  `bluffs.notes` oder `rationale`.
- Zählangaben („sechs Inforollen“) immer nachzählen.
- Tipps für den Storyteller dürfen nur steuern, was der Storyteller entscheidet (nicht die Ziele von Spielern).
