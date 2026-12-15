# Prüfbericht Trouble Brewing – 14 Spieler

## Regelprüfung

Prüfer: regel-pruefer · Validator: `0 Fehler`, Hints `tb-drunk-poisoner` (V1, V3), `tb-spy-ravenkeeper` (V3) · Basis 14 Spieler: 9 TF / 1 O / 3 M / 1 D.

### tb-14-einsteiger – BESTANDEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 9/1/3/1 = 14; „Neun Townsfolk“ stimmt | [Setup](https://wiki.bloodontheclocktower.com/Setup) |
| Drunk-Scheinrolle | Ravenkeeper, nicht im Spiel, nicht als Bluff; wacht nur bei Nachttod | [Drunk](https://wiki.bloodontheclocktower.com/Drunk) |
| Bluffs | Empath, Mayor, Butler | – |
| Nacht 1 | Poisoner → WW → Librarian → Investigator → Chef → FT → Spy ✓ | regeldetails.md |
| Virgin + Spy, Starpass | korrekt | [Spy](https://wiki.bloodontheclocktower.com/Spy) |

### tb-14-drei-gesichter – BESTANDEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Baron: 9→7 TF, 1→3 O → 7/3/3/1 = 14 ✓ | [Baron](https://wiki.bloodontheclocktower.com/Baron) |
| Drunk-Scheinrolle | Librarian, nicht im Spiel, nicht als Bluff | Drunk |
| Bluffs | Washerwoman, Undertaker, Saint (+Monk) | – |
| Nacht 1 | Drunk(Librarian) → Investigator → Chef → Empath → FT → Butler → Spy ✓ | regeldetails.md |
| Mayor, Butler, Spy-Registrierung | korrekt | – |

### tb-14-schuss-im-nebel – DURCHGEFALLEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 9/1/3/1 = 14; die fünf genannten Werkzeuge sind im Spiel | Setup |
| Drunk-Scheinrolle | Fortune Teller, nicht im Spiel, nicht als Bluff | Drunk |
| Bluffs | Chef, Empath, Butler | – |
| Nacht 1 | Poisoner → WW → Librarian → Investigator → Drunk(FT) → Spy ✓ | regeldetails.md |
| tips | **Fehler:** „Gift bevorzugt auf Slayer oder Mayor kann das Spiel kippen – bewusst dosieren.“ Das Giftziel wählt der Poisoner, nicht der Storyteller; als Ratschlag an Böse wäre es Spielertaktik, die nicht in storyteller_notes gehört. | [Poisoner](https://wiki.bloodontheclocktower.com/Poisoner) |
| rationale | Anmerkung: „nur unsichere laufende Infos“ – der Undertaker ist ebenfalls laufende Info und nicht per se unsicher. | – |

Korrektur: Tip ersetzen, z. B. „Ist der Slayer vergiftet, scheitert sein Schuss und ist verbraucht; vergifteter Mayor: kein Umlenken des Nachttods, kein Sieg bei drei Lebenden.“ rationale: „…als einzige Dämon-Info nur einen unsicheren ‚Fortune Teller‘ (Drunk)“.

## Balance-Kritik

Werkzeug: `python -m botc score` (Kalibrierung 14 Spieler: Mittel +1,78, SD 3,21). Tauschvorschläge an Kopien in `/tmp` durchgerechnet (Komplett-Kopie des Blocks: nur Text-Fehler E-NIGHT1/E-METRICS, kein E-SIMILAR).

### tb-14-einsteiger (z +0,38, P22) – OK MIT ANMERKUNGEN
- **Böse optimal:** Spy erkennt den Drunk-Ravenkeeper – der Imp tötet ihn gezielt, damit eine falsche Ravenkeeper-Info in die Stadt kommt. Poisoner auf FT oder Undertaker; Imp blufft Empath (Spy liefert stimmige Zahlen).
- **Gut optimal:** Washerwoman, Librarian (zeigt den Drunk – guter Lernmoment), Investigator, Chef, FT; Undertaker ab Tag 2; Monk, Virgin, Soldier. Viel Material.
- Erneut fehlt der Empath in einer Einsteiger-Variante (wie 12) – er ist hier sogar der empfohlene Imp-Bluff.
- **Optionaler Tausch:** Chef → Empath ergibt z **+0,69**, P22. Empath fällt dann als Bluff weg (Chef als Ersatz).

### tb-14-drei-gesichter (z −0,24, P62) – ÜBERARBEITEN
- **Böse optimal:** wie 13-barons-ball: Spy liest, Imp tötet Empath/FT, Saint-Bluff; Drunk-Librarian zeigt falsche Outsider.
- **Gut optimal:** Investigator, Chef, Empath, FT ohne Poisoner weitgehend verlässlich; Virgin, Soldier, Mayor.
- Kein Balance-, sondern ein Abwechslungsproblem: Distanz 0,21 zu `tb-11-barons-gefolge` (gleiche drei Outsider, Baron+Spy, Investigator/Empath/FT/Soldier/Mayor) und 0,31 zu `tb-13-barons-ball` (gleiche Minions). Wer 11, 13, 14 spielt, sieht dreimal denselben Beutel.
- **Tausch:** Scarlet Woman → Poisoner und Mayor → Undertaker, Schwierigkeit → **experte**: z **−0,87**, P62 (im Experten-Profil). Damit erscheint die im Block bisher nie genutzte Kombination Baron+Poisoner+Spy; Distanz zu 11 steigt auf 0,33. Lint `tb-drunk-poisoner` greift (Hint). Bluffs prüfen (Undertaker fällt weg, Mayor wird frei).

### tb-14-schuss-im-nebel (z −0,24, P62) – ÜBERARBEITEN
- **Böse optimal:** Spy kennt Slayer, Mayor, Monk, Ravenkeeper; Poisoner vergiftet den Slayer am Schuss-Tag; Imp meidet Ravenkeeper und Soldier, tötet Undertaker/Monk.
- **Gut optimal:** Nacht 1 Washerwoman, Librarian, Investigator; danach nur Undertaker (hinrichtungsabhängig, vergiftbar) und der Drunk-FT. Gut gewinnt über Slayer-Glück oder Mayor-Finale.
- Gleiches Muster wie `tb-12-schattenspiel` (Distanz 0,38, identische Drunk-Scheinrolle FT) und gleiches böses Team wie `tb-14-einsteiger`. Laufende Info praktisch null – Praxistest-1-Muster.
- **Tausch:** Soldier → Empath, Schwierigkeit → **fortgeschritten**: z **+0,07**, P62 (im Profil). Zusammen mit dem Tausch oben vertauschen die beiden Varianten ihre Rolle; die Datei hätte dann Einsteiger (P+Spy+SW), Fortgeschritten (P+Spy+SW, Endspielrollen) und Experte (Baron+Poisoner+Spy). Empath fällt als Bluff weg (Soldier als Ersatz).

### Feedback zur Heuristik
- `variant_distance` ignoriert `drunk_as`; 12-schattenspiel und 14-schuss-im-nebel haben beide den Drunk-FT. Vorschlag: Scheinrolle als Pseudo-Rolle mitzählen.
- E-SIMILAR prüft nur innerhalb einer Datei. Ein Hint für benachbarte Spielerzahlen (±3) unter 0,3 hätte 11-gefolge/14-drei-gesichter (0,21) gefunden.

## Regelprüfung (Runde 2)

Prüfer: regel-pruefer · Basis: `git show HEAD -- setups/` (5cb0c00) · Validator `python3 -m botc validate ../setups/trouble-brewing -v`: 0 Fehler, 0 Warnungen, nur Hints.

### tb-14-einsteiger – unverändert (nur Metriken) – BESTANDEN

### tb-14-schuss-im-nebel (jetzt fortgeschritten, Soldier → Empath) – BESTANDEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 9 TF / 1 O / 3 M / 1 D = 14 | [Setup](https://wiki.bloodontheclocktower.com/Setup) |
| Drunk-Scheinrolle | Fortune Teller – nicht im Spiel, nicht als Bluff | [Drunk](https://wiki.bloodontheclocktower.com/Drunk) |
| Bluffs | Chef, Soldier, Butler (+Virgin) – gut, nicht im Spiel | – |
| Nacht 1 | Poisoner → Washerwoman → Librarian → Investigator → Empath → Drunk(FT) → Spy ✓ | regeldetails.md |
| Befund Runde 1: Tip steuerte Gift | behoben: „Ist der Slayer vergiftet, scheitert sein Schuss und ist trotzdem verbraucht.“ | [Slayer](https://wiki.bloodontheclocktower.com/Slayer) |
| Befund Runde 1: „nur unsichere laufende Infos“ | behoben: Empath und Undertaker als laufende Infos, Drunk-FT benannt | – |
| rationale | Slayer, Mayor, Monk, Ravenkeeper, Empath, Undertaker im Spiel ✓; Soldier nur im Überarbeitungsvermerk; Imp-Taktik in rationale zulässig | – |

### tb-14-drei-gesichter (jetzt experte, Baron + Poisoner + Spy) – BESTANDEN MIT ANMERKUNGEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | Baron: 9→7 TF, 1→3 O → 7/3/3/1 = 14; watch_out-Zählung stimmt | [Baron](https://wiki.bloodontheclocktower.com/Baron) |
| Drunk-Scheinrolle | Librarian – nicht im Spiel, nicht als Bluff | Drunk |
| Bluffs | Washerwoman, Mayor, Saint (+Monk) – nicht im Spiel; Saint bei 3 Outsidern begründet | – |
| Nacht 1 | Poisoner → Drunk(Librarian) → Investigator → Chef → Empath → FT → Butler → Spy ✓ | regeldetails.md |
| Starpass ohne Scarlet Woman | „wählt der Storyteller einen lebenden Minion“ – korrekt, Scarlet-Woman-Satz korrekt entfernt | [Imp](https://wiki.bloodontheclocktower.com/Imp) |
| Spy-Registrierung | „nie als Dämon“ ✓ | [Spy](https://wiki.bloodontheclocktower.com/Spy) |
| rationale | Empath, FT, Undertaker, Virgin, Soldier im Spiel ✓; keine veralteten Verweise auf Mayor/Scarlet Woman | – |
| Anmerkung | „Der Baron bringt drei Outsider“ – ungenau wie in TB 15 Runde 1: Basis ist 1 Outsider, der Baron fügt 2 hinzu. | Baron |

Korrektur (empfohlen): „Mit dem Baron (+2) sind drei Outsider im Spiel: …“
