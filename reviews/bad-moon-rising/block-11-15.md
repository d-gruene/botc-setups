# Block-Kritik Bad Moon Rising – 11 bis 15 Spieler

## Balance-Kritik (Abwechslung über den Block)

### Kennzahlen
| Spieler | einsteiger | fortgeschritten | experte |
|---|---|---|---|
| 11 | Zombuul, z +0,40, P21 | Shabaloth, z −0,04, P47 | Pukka, z −0,33, P73 |
| 12 | Po, z +0,32, P27 | Zombuul, z −0,11, P52 | Shabaloth, z −0,25, P76 |
| 13 | Po, z +0,05, P54 | Pukka, z −0,49, P54 | Zombuul, z −0,31, P82 |
| 14 | Shabaloth, z +0,36, P32 | Pukka, z −0,02, P60 | Po, z −0,28, P83 |
| 15 | Zombuul, z +0,41, P37 | Pukka, z +0,03, P63 | Shabaloth, z −0,22, P84 |

Alle z-Werte liegen zwischen −0,5 und +0,4. Die Staffelung (einsteiger > fortgeschritten > experte) ist sauber, aber eng. Ich halte einige Beutel für deutlich schiefer, als die Zahl zeigt (siehe Einzelberichte).

### Dämonen – gut verteilt
Zombuul 4×, Shabaloth 4×, Pukka 4×, Po 3×. Kein Dämon zweimal hintereinander in derselben Schwierigkeit. Der Pukka kommt nie bei Einsteigern vor (Lint), das ist korrekt.

### Minions – zu einseitig
- Assassin 12/15, Devil's Advocate 11/15, Mastermind 11/15, Godfather nur 5/15.
- Bei 13–15 (drei von vier Minions) gibt es nur vier mögliche Trios. **Devil's Advocate + Assassin + Mastermind kommt in 5 von 9 Beuteln vor** (13-einsteiger, 14-einsteiger, 14-schleichendes-gift, 15-giftiger-mond, 15-schlachtfest). Bei 14 und 15 tragen jeweils zwei Varianten identische Minions.
- Wo der Godfather vorkommt, ist er zweimal (12-pate, 15-einsteiger) als −1 mit nur einem Outsider gebaut und damit fast funktionslos.
- **Vorschlag:** 14-schleichendes-gift → Godfather +1 (Fool → Tinker, Pacifist → Tea Lady; z −0,53) und 15-schlachtfest → Godfather +1 (Fool → Tinker, Pacifist → Courtier; z −0,59). Danach: Devil's Advocate/Assassin/Mastermind nur noch 3/9, jede Spielerzahl mit höchstens einem doppelten Trio.

### Courtier/Minstrel-Häufung
- **Minstrel in 14 von 15 Beuteln** (fehlt nur in 11-giftmischer), Courtier in 8, beide zusammen in 8. Das Lint `bmr-courtier-minstrel` schiebt jedes Mal um +0,5. Ich vermute, dass das Paar oft als bequemer Ausgleich für den Balance-Index dient.
- Der Minstrel ist bei 11–15 als „Nach Minion-Hinrichtung sind alle betrunken“ wenig spürbar, aber wer jede Woche spielt, sieht ihn immer. Vorschlag: in mindestens zwei weiteren Beuteln (z. B. 13-gift-und-gewalt, 15-giftiger-mond) Minstrel → Gambler/Grandmother oder Courtier, je nach Bedarf.

### Info vs. Schutz
Wiederkehrendes Muster: schutzreich, infoarm (11-doppelschlag, 13-gift-und-gewalt, 14-einsteiger, 14-schleichendes-gift, 15-schlachtfest). Die Heuristik wertet Schutz und Info gleich (Fool 1 = Grandmother 2 − 1 Risiko), daher fällt das nicht auf. 14-einsteiger braucht deshalb eine Überarbeitung.

### Lunatic-Einsatz
Vier Einsätze (11-giftmischer, 12-wahnsinnige-nacht, 14-schattendaemon, 15-schlachtfest), alle im Experten-Profil, nie bei Einsteigern: gut. Aber dreimal `lunatic_as: po`, davon zweimal mit einem anderen echten Dämon (Pukka, Shabaloth). Dort passen die Todesmuster nicht zur Lunatic-Vorstellung, und der Lunatic durchschaut sich schnell. Vorschlag: 11-giftmischer `lunatic_as: pukka`.

### Outsider
Goon 6×, Moonchild 5×, Tinker 4×, Lunatic 4×: ausgewogen.

### Urteile im Überblick
| Variante | Urteil |
|---|---|
| 11-einsteiger | OK MIT ANMERKUNGEN |
| 11-doppelschlag | OK MIT ANMERKUNGEN (Fool → Grandmother) |
| 11-giftmischer | OK MIT ANMERKUNGEN (Lunatic als Pukka) |
| 12-einsteiger | OK MIT ANMERKUNGEN (Pacifist → Gambler) |
| 12-pate | **ÜBERARBEITEN** (Goon → Tinker, z +0,18) |
| 12-wahnsinnige-nacht | OK MIT ANMERKUNGEN |
| 13-einsteiger | OK MIT ANMERKUNGEN |
| 13-gift-und-gewalt | OK MIT ANMERKUNGEN (Fool → Grandmother) |
| 13-der-schlafende | OK MIT ANMERKUNGEN (Innkeeper → Chambermaid) |
| 14-einsteiger | **ÜBERARBEITEN** (Fool → Grandmother, Pacifist → Chambermaid) |
| 14-schleichendes-gift | OK MIT ANMERKUNGEN (Godfather +1) |
| 14-schattendaemon | OK |
| 15-einsteiger | OK MIT ANMERKUNGEN (Pacifist → Exorcist) |
| 15-giftiger-mond | OK MIT ANMERKUNGEN |
| 15-schlachtfest | OK MIT ANMERKUNGEN (Godfather +1) |

### Feedback zur Heuristik
1. **Godfather-Macht ist konstant 3**, unabhängig von seinem Auslöser. Mit −1 und nur einem Outsider (Goon/Moonchild) löst er höchstens einmal aus, mit Tinker steuert der Storyteller den Auslöser. Vorschlag: Lint mit Shift +0,5 (zugunsten Gut) für „Godfather und nur ein Outsider, der nicht der Tinker ist“, analog zu `bmr-godfather-no-outsiders`.
2. **Info und Schutz sind austauschbar gewichtet.** Fool → Grandmother oder Innkeeper → Chambermaid ändert z kaum, ist aber spielerisch ein großer Unterschied. Vorschlag: Lint „wenig Info“ für alle Schwierigkeiten (nicht nur Einsteiger), mit Shift −0,5, wenn ≤ 2 aus Grandmother/Chambermaid/Gambler/Gossip. Außerdem sollte der Exorcist im Lint `bmr-low-info-beginner` nicht als Info zählen.
3. **Schutzrollen gegen Zombuul sind überbewertet.** Innkeeper, Tea Lady und Sailor zählen Schutz 2–3, obwohl der Zombuul fast nie tötet. Pacifist und Fool helfen dem Zombuul sogar (todlose Tage). Vorschlag: `bmr-zombuul-stall` mit Shift (−0,5) versehen und Pacifist dort stärker gewichten.
4. **Shabaloth ohne Courtier, mit wenig Info**, ist bei 11–12 Spielern härter als z zeigt (11-doppelschlag, 12-wahnsinnige-nacht). `bmr-shabaloth-small` greift nur bis 8 Spieler; ein schwächerer Shift (−0,5) bis 12 Spieler wäre zu prüfen.
5. **`bmr-courtier-minstrel` (+0,5) belohnt die Kombination pauschal.** Der Minstrel wirkt nur nach einer Minion-Hinrichtung. Der Bonus führt vermutlich dazu, dass das Paar übernutzt wird (8/15). Vorschlag: Shift auf +0,25 senken oder einen Abwechslungs-Lint auf Blockebene einführen.
6. Bei Lunatic-Einsätzen wäre ein Hinweis-Lint nützlich, wenn `lunatic_as` nicht dem echten Dämon entspricht: „Die Lunatic-Illusion hält nur kurz.“

Gerechnete Tauschvarianten liegen als Kopien unter `/tmp/bk1115/` (nicht Teil des Repos).
