# Block-Bericht Bad Moon Rising – 16 bis 20 Spieler

## Balance-Kritik (Abwechslung über den Block)

Grundlage: `python3 -m botc score ../setups/bad-moon-rising` und eigene Zählung der 15 Varianten. Bei 16–20 Spielern liegt immer der 15er-Kern im Spiel (9 TF, 2 OS, 3 M, 1 D). Von den 13 Townsfolk fehlen also nur 3–4, von 4 Minions nur einer. Abwechslung entsteht hier nur über die **wenigen Ausschlüsse** – umso wichtiger ist es, sie bewusst zu verteilen.

| Befund | Häufigkeit | Bewertung |
|---|---|---|
| Minions Devil's Advocate + Assassin + Mastermind | 10/15 (alle drei 17er) | zu monoton; es gibt nur 4 Minion-Kombinationen, Ziel etwa 4/4/4/3 |
| Godfather | 5/15, davon 4× mit −1 Outsider und als einzigem Outsider Goon oder Lunatic | Godfather praktisch nur Info-Minion; „Godfather + nur Goon“ dreimal (18-E, 18-F, 19-E) |
| Assassin / Devil's Advocate / Pacifist / Gossip | 14 / 14 / 14 / 15 von 15 | in praktisch jedem Spiel dieselben vier Rollen |
| Lunatic | 9/15, in jeder Fortgeschrittenen- und Experten-Variante außer 18-F | Ursache: Ohne Lunatic fällt die Komplexität von P84 auf P37 (nachgerechnet bei 16-X und 19-X), das Experten-Profil erzwingt ihn praktisch |
| Lunatic als Shabaloth mit echtem Po | 16-F, 18-X | Wiederholung, und die Tarnung passt schlecht |
| Courtier + Minstrel | 4/5 Einsteiger-Varianten | die zwei stärksten Konter immer in der Einsteiger-Variante; beide Varianten fühlen sich gleich an |
| Grandmother fehlt | 17-E, 17-F, 18-X, 19-X, 20-F, 20-X | auch in der Einsteiger-Variante 17-E |
| Dämonen | Po 5, Zombuul 4, Pukka 3, Shabaloth 3 | in Ordnung |

**Info gegen Schutz:** Das bekannte Muster besteht weiter. 17-E (Einsteiger) und 20-F haben nur 1–3 echte Inforollen bei 5–6 Verhinderern. Verkehrt herum: Die Experten-Variante 17-X hat mehr Info als die Einsteiger-Variante 17-E.

**Traveller:** Bei 19 (4 Traveller) und 20 (5 Traveller) sind Bishop bzw. Bishop **und** Voudon zwingend dabei, wenn nur die empfohlenen BMR-Traveller angeboten werden. Die Einsteiger-Notiz „zuerst Apprentice, Matron oder Judge“ ist dort unerfüllbar. Ein böser Voudon oder Bishop in einem 20er-Spiel verschiebt die Balance stärker als jeder Rollentausch im Kern, und z bildet das nicht ab. Bei `evil_max: 1` sollte die Notiz ausdrücklich sagen, dass Bishop und Voudon gut bleiben sollten.

**Bluffs:** Die Bluffs sind fast überall erzwungen (nur 3–4 Townsfolk außerhalb des Spiels) und regelkonform; der Fool wird beim Zombuul korrekt nie vergeben. Schwache Stellen:
- Der Exorcist-Bluff beim Zombuul (16-E, 19-E) ist riskant, weil die Chambermaid im Spiel ist und der Zombuul nicht jede Nacht wacht.
- Der Chambermaid-Bluff in 19-F lässt sich bei vielen nächtlich wachen Rollen kaum glaubwürdig durchhalten.
- Der Tea-Lady-Bluff in 17-X ist riskant (der „tote“ Zombuul gilt nicht als lebender Nachbar).

**Urteile:**

| Variante | Urteil | Vorschlag (nachgerechnet) |
|---|---|---|
| 16-E | OK MIT ANMERKUNGEN | `mastermind → godfather`, `tinker → fool`: z +0,85, P37 |
| 16-F | OK MIT ANMERKUNGEN | `lunatic_as → zombuul` (z unverändert) |
| 16-X | OK MIT ANMERKUNGEN | – |
| 17-E | **ÜBERARBEITEN** | `fool → grandmother`: z +0,60, P37 (Bluff-Alternative → fool) |
| 17-F | OK MIT ANMERKUNGEN | – |
| 17-X | **ÜBERARBEITEN** | `devilsadvocate → godfather`, `+tinker`, `−pacifist`: z −1,04, P84 |
| 18-E | OK MIT ANMERKUNGEN | – |
| 18-F | OK MIT ANMERKUNGEN | `devilsadvocate → mastermind`: z −0,03, P63 |
| 18-X | OK MIT ANMERKUNGEN | `lunatic_as → zombuul` (z unverändert) |
| 19-E | OK MIT ANMERKUNGEN | `mastermind → devilsadvocate`: z +0,22, P16; Traveller-Notiz |
| 19-F | OK MIT ANMERKUNGEN | Bluff `chambermaid ↔ minstrel` |
| 19-X | **ÜBERARBEITEN** | `mastermind → godfather`, `+tinker`, `−pacifist`: z −1,30, P63 |
| 20-E | **ÜBERARBEITEN** (Traveller) | Traveller-Pool/Notiz; optional `courtier → gambler`: z −0,28, P16 |
| 20-F | **ÜBERARBEITEN** | `fool → grandmother`: z −0,03, P63; Bluffs professor, courtier, exorcist |
| 20-X | OK MIT ANMERKUNGEN | optional `tealady → grandmother`: z −0,54, P84 |

Mit allen Vorschlägen sieht die Minion-Verteilung so aus: Devil's Advocate + Assassin + Mastermind 7×, Godfather + Assassin + Devil's Advocate 5×, Godfather + Mastermind + Assassin 2×, Godfather + Mastermind + Devil's Advocate 1×. Godfather-Varianten mit +1 Outsider: 17-X, 19-X, 20-X.

### Feedback zur Heuristik
1. **Info wird gegenüber Schutz unterbewertet.** `fool → grandmother` ändert z um 0 (17-E, 20-F). `pacifist → gambler` und `courtier → gambler` senken z, `tealady → grandmother` macht 20-X laut Zahl *böser* (−0,28 → −0,54). Laut TPI ist Info die Stärke von Gut. Die Gewichte belohnen das beobachtete Muster „schutzreich, infoarm“ sogar. Vorschlag: In BMR `risk` von Grandmother und Gambler auf 0,5 senken oder Fool/Pacifist auf `protection` 0,5. Alternativ einen Lint, der bei ≥ 5 Verhinderern und ≤ 2 Info-Rollen das Ergebnis schiebt.
2. **`bmr-low-info-beginner` greift bei 15er-Kernen zu spät.** Die Schwelle „≤ 1“ passt für 7–9 Spieler. Bei 15 Kernspielern sind zwei bis drei Inforollen schon infoarm (17-E bleibt unentdeckt). Vorschlag: Schwelle mit der Spielerzahl skalieren (z. B. ab 13 Spielern ≤ 2 Info-Rollen außer Gossip).
3. **Das Komplexitätsperzentil erzwingt den Lunatic.** Im 15er-Kern ist die Verteilung so schmal, dass ohne Lunatic (complexity 3) P55 kaum erreichbar ist (16-X: P84 → P37). Daher kommt die Lunatic-Häufung. Vorschlag: Bei 13–15 Spielern die Profilgrenzen für Komplexität lockern, oder Spieler-Interaktionen (Godfather mit 3 Outsidern, Pukka mit Goon) als Komplexitäts-Zuschlag werten.
4. **Traveller fehlen in z.** Bei 19–20 Spielern sind Bishop oder Voudon zwingend, und ein böser Traveller ist eine Stimme mehr. Mindestens ein Hinweis-Lint wäre sinnvoll: „Pool erzwingt Bishop/Voudon bei Einsteiger“.
5. **Spielerzahl-abhängige Dämonenstärke.** Der Zombuul ist im 15er-Kern schwächer (tägliche Hinrichtungen, er tötet kaum), Pukka-Gift auf wenig Info stärker. Die festen Gewichte bilden das nicht ab; 20-X liegt nach meinem Urteil eher bei −1 als bei −0,28.
6. **z ist bei 16–20 stark gerastert.** Rohwert-SD etwa 3,95, also 0,25 z pro Punkt; fünf Varianten liegen exakt bei −0,03. Feine Unterschiede zwischen Varianten sind damit nicht interpretierbar.
