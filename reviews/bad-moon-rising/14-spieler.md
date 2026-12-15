# Prüfbericht Bad Moon Rising – 14 Spieler

## Balance-Kritik

Kennzahlen: einsteiger z=+0,36 / P32 · schleichendes-gift z=−0,02 / P60 · schattendaemon z=−0,28 / P83.

### bmr-14-einsteiger „Sichere Mauern“ (Shabaloth, Devil's Advocate, Assassin, Mastermind, Tinker)
- **Kein Info-Kern für Einsteiger.** Die einzigen „Info“-Rollen sind Gossip (öffentliche Behauptung, Ergebnis nur über Tode ablesbar) und Exorcist (keine eigene Info). Das Lint `bmr-low-info-beginner` wird nur knapp umgangen, weil es den Exorcist als Info zählt. Neulinge haben bis Tag 2 buchstäblich keine Hinweise auf den Dämon. Das widerspricht `knowledge/bad-moon-rising.md` („mindestens zwei Info- oder Aktionsrollen“).
- **Böse optimal:** Der Shabaloth tötet zwei pro Nacht, der Assassin durchbricht den Schutz. Der Devil's Advocate und der Mastermind retten Böse vor Fehlhinrichtungen. Böse muss sich kaum anstrengen: Ohne Info richtet Gut zufällig hin.
- **Gut optimal:** Sehr viel Schutz (Sailor, Innkeeper, Tea Lady, Pacifist, Fool, Exorcist) bremst das Sterben. Gut überlebt lange, weiß aber nichts. Das Lernziel „Schutz einteilen“ ist nachvollziehbar, aber ohne Information fühlt sich BMR für Neulinge zufällig an.
- Der Pacifist bei Einsteigern verwechselt sich mit dem Devil's Advocate (beide: „überlebt Hinrichtung“) und vergrößert die Verwirrung.
- **Urteil: ÜBERARBEITEN.** Fool → Grandmother und Pacifist → Chambermaid (z +0,36 → +0,36, P32 unverändert; die Heuristik sieht keinen Unterschied). Bluffs dann: Gambler, Courtier, Fool. Mindestens Fool → Grandmother (z +0,36) ist Pflicht.

### bmr-14-schleichendes-gift „Schleichendes Gift“ (Pukka, Devil's Advocate, Assassin, Mastermind, Moonchild)
- **Böse optimal:** Der Pukka vergiftet die Grandmother oder den Gambler, der Assassin tötet den Innkeeper. Devil's Advocate und Mastermind sichern Fehlhinrichtungen ab. Die Moonchild-Wahl nach ihrem Tod ist ein gutes Werkzeug für böse Fehlinformation in der Diskussion.
- **Gut optimal:** Der Courtier nennt „Pukka“, sobald die verzögerten Tode das Muster verraten. Damit ist der Dämon drei Nächte stumm, eine starke Antwort. Info liefern nur Grandmother (einmalig) und Gambler (riskant). Der Exorcist gibt Signale über Nächte ohne Tod.
- Wie bei 13-gift-und-gewalt ist der Beutel schutzreich und infoarm. Zusammen mit 14-einsteiger heißt das: zwei von drei 14er-Varianten ohne echten Info-Kern.
- Exakt dasselbe Minion-Trio wie bei 14-einsteiger (Devil's Advocate, Assassin, Mastermind). Der Unterschied liegt nur beim Dämon.
- **Urteil: OK MIT ANMERKUNGEN.** Bevorzugt: Mastermind → Godfather (+1), dabei Fool → Tinker und Pacifist → Tea Lady (z −0,02 → −0,53, Komplexität P60 → P32; beides im Profil 'fortgeschritten'). Das bricht die Trio-Wiederholung, und mit Pukka statt Mehrfach-Killer löst es `bmr-death-chain` nicht aus. Die Bluffs müssen dann Tea Lady verlieren (z. B. Professor, Chambermaid, Pacifist). Minimal: Pacifist → Chambermaid (z −0,02, P60 unverändert). Fool → Chambermaid hebt die Komplexität dagegen auf P83, außerhalb des Profils.

### bmr-14-schattendaemon „Schattendämon“ (Po, Godfather +1, Devil's Advocate, Assassin, Tinker, Lunatic als Po)
- **Böse optimal:** Der Po kennt die Ziele des Lunatic und spiegelt sie, auch das Aufladen. Der Lunatic ist dann völlig überzeugt und zieht als „Dämon“ Gut-Stimmen auf sich. Eine Dreifach-Nacht, dazu Godfather-Kill (nach Tinker-Tod am Tag) und Assassin, bringt 5 Tote in einer Nacht. Das ist bei 14 Spielern noch tragbar.
- **Gut optimal:** Chambermaid, Gossip, Exorcist; Courtier auf „Po“ ist der Joker. Der Exorcist auf dem Po verhindert eine Dreifach-Nacht (Achtung: Ob eine geblockte Nacht als „niemand gewählt“ zählt und den Po auflädt, sollte der Regelprüfer klären).
- Gut hat mit Professor, Tea Lady und Innkeeper genug Puffer. Ein spannender Experten-Beutel, der Lunatic passt hier am besten von allen vier Lunatic-Einsätzen, weil Rolle und echter Dämon übereinstimmen.
- Wie bei 13-gift: Der Storyteller entscheidet über den Tod des Tinker und damit über den Godfather-Kill. Das gehört in `watch_out`.
- **Urteil: OK.**

### Feedback zur Heuristik
- Info und Schutz zählen gleich: Fool → Grandmother und Pacifist → Chambermaid ändern z nicht (+0,36), machen 14-einsteiger aber erst spielbar. Der Exorcist sollte im Lint `bmr-low-info-beginner` nicht als Info zählen. Siehe `reviews/bad-moon-rising/block-11-15.md`.

## Regelprüfung

Geprüft von `regel-pruefer` am 2026-12-15. Werkzeug: `python -m botc validate ../setups/bad-moon-rising -v` → 0 Fehler, 0 Warnungen; Hinweis `bmr-courtier-minstrel` (schleichendes-gift, schattendaemon). Nacht-1-Listen stimmen mit `python -m botc nightorder` überein.
Basisverteilung 14 Spieler: 9 Townsfolk / 1 Outsider / 3 Minions / 1 Dämon ([Setup](https://wiki.bloodontheclocktower.com/Setup)). Keine Traveller.

### bmr-14-einsteiger – Sichere Mauern

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok | s. o. |
| Verteilung | kein Modifikator → 9 TF, 1 OS (Tinker), 3 M, 1 D (Shabaloth) – passt | Setup |
| Traveller | 0 – korrekt | – |
| Nacht 1 | Minion-Info → Dämon-Info → Sailor → Devil's Advocate – vollständig, korrekt | [Sailor](https://wiki.bloodontheclocktower.com/Sailor), [Devil's Advocate](https://wiki.bloodontheclocktower.com/Devil%27s_Advocate) |
| Tea Lady | korrekt; die Nachbarn sind auch vor Hinrichtung geschützt, nur der Assassin umgeht den Schutz – ggf. ergänzen | [Tea Lady](https://wiki.bloodontheclocktower.com/Tea_Lady) |
| Shabaloth, Assassin, Devil's Advocate, Mastermind | korrekt; alle vier genannten Schutzrollen sind im Spiel | [Shabaloth](https://wiki.bloodontheclocktower.com/Shabaloth), [Assassin](https://wiki.bloodontheclocktower.com/Assassin), [Mastermind](https://wiki.bloodontheclocktower.com/Mastermind) |
| Rationale | Aufzählung der Schutzrollen nachgezählt – stimmt | – |
| Bluffs | Grandmother, Gambler, Courtier (+ Chambermaid) – gut, nicht im Spiel | – |

**Urteil: BESTANDEN**

### bmr-14-schleichendes-gift – Schleichendes Gift

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok (1 Hinweis) | s. o. |
| Verteilung | 9 TF, 1 OS (Moonchild), 3 M, 1 D (Pukka) – passt | Setup |
| Traveller | 0 – korrekt | – |
| Nacht 1 | Minion-Info → Dämon-Info → Sailor → Courtier → Devil's Advocate → Pukka → Grandmother – vollständig, korrekt | [Pukka](https://wiki.bloodontheclocktower.com/Pukka), [Grandmother](https://wiki.bloodontheclocktower.com/Grandmother) |
| Pukka | korrekt | Pukka |
| Moonchild, Assassin, Devil's Advocate, Mastermind | korrekt | [Moonchild](https://wiki.bloodontheclocktower.com/Moonchild) |
| Rationale „Courtier gegen den Pukka“ | regelkonform (Courtier wählt eine Rolle, 3 Nächte/3 Tage betrunken) | [Courtier](https://wiki.bloodontheclocktower.com/Courtier) |
| Bluffs | Professor, Tea Lady, Chambermaid (+ Gossip) – gut, nicht im Spiel | – |

**Urteil: BESTANDEN**

### bmr-14-schattendaemon – Schattendämon

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Validator | ok (1 Hinweis) | s. o. |
| Verteilung | Godfather +1 → 8/2/3/1; tatsächlich 8 TF, 2 OS (Tinker, Lunatic), 3 M, 1 D (Po) – passt; Zählangabe korrekt; `lunatic_as: po` (gleicher Dämon wie der echte) zulässig | [Godfather](https://wiki.bloodontheclocktower.com/Godfather), [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic) |
| Traveller | 0 – korrekt | – |
| Nacht 1 – Reihenfolge | Minion-Info → Lunatic → Dämon-Info → Courtier → Godfather → Devil's Advocate → Chambermaid – korrekt | Lunatic |
| Nacht 1 – Lunatic | **FEHLER**: „sein Angriffsziel merken“. Der Po handelt in Nacht 1 nicht, also wählt der Lunatic-„Po“ kein Ziel. Ein Wecken zur Zielwahl würde die Rolle verraten | Lunatic, [Po](https://wiki.bloodontheclocktower.com/Po) |
| Nacht 1 – Dämon-Info | unvollständig: Der Dämon sieht in Nacht 1 auch das Lunatic-Token und den Lunatic-Spieler | Lunatic |
| Godfather | korrekt; Godfather sieht Tinker **und** Lunatic. Ergänzbar: Ein vom Devil's Advocate geretteter Outsider löst keinen Godfather-Kill aus | Godfather |
| Po, Assassin | korrekt. Ergänzbar: Wählt der Exorcist den Po, zählt die Nacht nicht als „niemand gewählt“ | Po, [Exorcist](https://wiki.bloodontheclocktower.com/Exorcist) |
| Bluffs | Sailor, Fool, Gambler (+ Pacifist) – gut, nicht im Spiel | – |

**Urteil: DURCHGEFALLEN** – Korrektur:
1. Nacht-1-Punkt Lunatic: „Lunatic - wie den Dämon (Po) wecken: beliebige Spieler als seine Minions zeigen, drei Bluffs zeigen. Kein Angriffsziel, weil der Po in Nacht 1 nicht handelt.“
2. Dämon-Info um „und den Lunatic (Token und Spieler)“ ergänzen.

## Regelprüfung (Runde 2)

Geprüft: `python3 -m botc validate ../setups/bad-moon-rising -v` → 0 Fehler, 0 Warnungen (nur Hinweise); Diff `git diff 14971e1 HEAD -- setups/`; Nacht-1-Listen mit `python3 -m botc nightorder` verglichen (alle gleich); Verteilung und Bluffs (gut, nicht im Spiel) für jede geänderte Variante von Hand nachgezählt. Unveränderte, in Runde 1 bestandene Aussagen nicht erneut geprüft. Der Hinweis `bmr-zombuul-fool-bluff` erscheint bei jedem Zombuul, auch ohne Fool-Bluff (Lint-Bedingung `all: [zombuul]`). Das ist kein Befund.

### bmr-14-einsteiger – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Pacifist, Fool → Grandmother, Chambermaid | 9/1/3/1 ✓; Nacht 1: Sailor → Devil's Advocate → Grandmother → Chambermaid ✓ | [Grandmother](https://wiki.bloodontheclocktower.com/Grandmother), [Chambermaid](https://wiki.bloodontheclocktower.com/Chambermaid) |
| Rationale | Schutzrollen (Sailor, Innkeeper, Tea Lady, Exorcist) alle im Spiel ✓ | – |
| Bluffs neu | gambler, courtier, fool + pacifist – gut, nicht im Spiel ✓ (Shabaloth, Fool-Bluff zulässig) | – |
| Assassin-Text | generisch ✓ | [Assassin](https://wiki.bloodontheclocktower.com/Assassin) |

### bmr-14-schleichendes-gift – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Pacifist → Chambermaid | 9/1/3/1 ✓; Chambermaid in Nacht 1 nach Grandmother ✓; keine Pacifist-Reste im Text ✓ | [Chambermaid](https://wiki.bloodontheclocktower.com/Chambermaid) |
| Bluffs neu | professor, tealady, pacifist + gossip – gut, nicht im Spiel ✓ | – |

### bmr-14-schattendaemon – BESTANDEN

| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Befund R1 (Lunatic-Ziel in Nacht 1) | behoben: kein Ziel (Po handelt in Nacht 1 nicht) ✓ | [Lunatic](https://wiki.bloodontheclocktower.com/Lunatic), [Po](https://wiki.bloodontheclocktower.com/Po) |
| Befund R1 (Dämon-Info) | behoben ✓ | Lunatic |
| Godfather-Satz | ergänzt; Devil's Advocate ist im Spiel ✓ | [Godfather](https://wiki.bloodontheclocktower.com/Godfather) |
