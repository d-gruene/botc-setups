# Prüfbericht Trouble Brewing – 12 Spieler

## Regelprüfung

Prüfer: regel-pruefer · Validator: `0 Fehler`, Hints `tb-drunk-poisoner` (alle), `tb-spy-ravenkeeper` (V3) · Basis 12 Spieler: 7 TF / 2 O / 2 M / 1 D.

### tb-12-einsteiger – BESTANDEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7/2/2/1 = 12, 0 Traveller | [Setup](https://wiki.bloodontheclocktower.com/Setup) |
| Drunk-Scheinrolle | Monk, nicht im Spiel, nicht als Bluff | [Drunk](https://wiki.bloodontheclocktower.com/Drunk) |
| Bluffs | Washerwoman, Chef, Butler (Outsider-Bluff begründet) | – |
| Nacht 1 | Poisoner → Librarian → Investigator → Fortune Teller ✓ | regeldetails.md |
| Recluse-Registrierung (Investigator, FT, Undertaker, Ravenkeeper) | korrekt, alle im Spiel | [Recluse](https://wiki.bloodontheclocktower.com/Recluse) |
| Starpass / Scarlet Woman | korrekt | [Scarlet Woman](https://wiki.bloodontheclocktower.com/Scarlet_Woman) |

### tb-12-heilige-trunkenheit – DURCHGEFALLEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7/2/2/1 = 12 | Setup |
| Drunk-Scheinrolle | Slayer, nicht im Spiel, nicht als Bluff | Drunk |
| Bluffs | Monk, Ravenkeeper, Soldier (+Chef) – ok | – |
| Nacht 1 | Poisoner → Washerwoman → Librarian → Investigator → Empath ✓ | regeldetails.md |
| Saint (vergiftet), Mayor, Starpass | korrekt | [Saint](https://wiki.bloodontheclocktower.com/Saint), [Mayor](https://wiki.bloodontheclocktower.com/Mayor) |
| rationale | **Fehler:** „sein Schuss geht ins Leere, verrät aber womöglich, wer nicht der Dämon ist.“ Der Schuss eines Drunk-Slayers scheitert immer – auch auf den Dämon. Er verrät nichts, sondern führt eher in die Irre. | [Drunk](https://wiki.bloodontheclocktower.com/Drunk) |
| tips | **Fehler:** „Gift auf den Saint ist ein starkes Mittel; nur einsetzen, wenn es das Spiel spannend hält.“ Das Giftziel wählt der Poisoner-Spieler, nicht der Storyteller. | [Poisoner](https://wiki.bloodontheclocktower.com/Poisoner) |

Korrekturen: rationale → „sein Schuss scheitert immer – auch auf den Dämon – und kann Gut so auf eine falsche Fährte führen.“ Tip streichen oder ersetzen, z. B. „Ist der Saint vergiftet und wird hingerichtet, verliert Gut nicht – das öffentlich nicht erklären.“

### tb-12-schattenspiel – BESTANDEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7/2/2/1 = 12 | Setup |
| Drunk-Scheinrolle | Fortune Teller, nicht im Spiel, nicht als Bluff | Drunk |
| Bluffs | Washerwoman, Chef, Soldier (+Mayor) | – |
| Nacht 1 | Poisoner → Librarian → Investigator → Drunk(FT) → Spy ✓ | regeldetails.md |
| Virgin + Spy, Slayer verbraucht | korrekt | [Spy](https://wiki.bloodontheclocktower.com/Spy), [Slayer](https://wiki.bloodontheclocktower.com/Slayer) |
| Hint tb-spy-ravenkeeper | in rationale thematisiert (Taktik dort zulässig) | – |

### Vorschlag für regeldetails.md
- **Drunk-Slayer:** Sein Schuss scheitert immer, auch auf den Dämon – er liefert keine Information über das Ziel. [Drunk](https://wiki.bloodontheclocktower.com/Drunk)
- **Poisoner:** Das Giftziel wählt der Poisoner-Spieler. Storyteller-Tipps dürfen nicht so formuliert sein, als steuere der Storyteller das Gift (wiederkehrend: TB 12, TB 14). [Poisoner](https://wiki.bloodontheclocktower.com/Poisoner)

## Balance-Kritik

Werkzeug: `python -m botc score` (Kalibrierung 12 Spieler: Mittel −1,08, SD 3,26). Tauschvorschläge an Kopien in `/tmp` durchgerechnet.

### tb-12-einsteiger (z +0,33, P42) – OK MIT ANMERKUNGEN
- **Böse optimal:** Poisoner auf Fortune Teller, Imp tötet Undertaker; Recluse-Registrierung lenkt FT und Investigator. Imp blufft Washerwoman/Chef oder Butler.
- **Gut optimal:** Librarian zeigt Recluse oder Drunk (zwei Outsider), Investigator einen Minion, FT sucht, Undertaker bestätigt. Virgin und Soldier sind feste Anker.
- Drei Fehlinformationsquellen (Poisoner, Drunk, Recluse) für Einsteiger – mehr als im TPI-Startbeutel (dort Scarlet Woman statt Poisoner). Gleichzeitig fehlt der Empath, die einsteigerfreundlichste laufende Info.
- Drunk-Monk wiederholt `tb-11-einsteiger` (stumme Fehlinformation, siehe 11).
- **Tausch:** Soldier → Empath ergibt z **+0,64**, P42 (im Profil); zusätzlich `drunk_as: chef` statt Monk (z unverändert) macht den Drunk sichtbar und unterscheidet die Variante von 11. Empath ist dann kein Bluff-Kandidat mehr; Soldier wird frei als Bluff. **Achtung:** Nicht mit dem optionalen Tausch bei `tb-12-schattenspiel` kombinieren – zusammen E-SIMILAR (0,29).

### tb-12-heilige-trunkenheit (z +0,02, P42) – OK MIT ANMERKUNGEN
- **Böse optimal:** Imp blufft Monk/Ravenkeeper/Soldier; Böse kennt den Saint nicht (kein Spy) und muss auf einen Saint-Claim warten. Hauptwaffe: Drunk-Slayer schießt auf den Imp und „entlastet“ ihn.
- **Gut optimal:** Washerwoman, Librarian (zeigt Saint oder Drunk – enttarnt den Slayer evtl. als Drunk), Investigator, Empath, Undertaker, Virgin – sehr viel Information. Mayor-Finale realistisch.
- Rationale-Satz „Schuss … verrät aber womöglich, wer nicht der Dämon ist“ ist balance-relevant falsch: Der Schuss des Drunk verrät **nichts**, er erzeugt einen falschen Freispruch. Bitte umformulieren.
- Schwierigkeit passt; Saint macht frühe Fehlhinrichtungen teuer, Gut hat aber genug Info, um vorsichtig zu sein.

### tb-12-schattenspiel (z −0,28, P80) – OK MIT ANMERKUNGEN
- **Böse optimal:** Spy kennt Slayer, Virgin, Ravenkeeper, Monk; Poisoner vergiftet den Slayer am Tag seines Claims oder den Undertaker; Imp meidet den Ravenkeeper und tötet den Monk. Spy-gestützte Bluffs (Washerwoman/Chef) halten bis ins Finale.
- **Gut optimal:** Librarian, Investigator, Virgin-Test an Tag 1; danach nur noch Undertaker – und der braucht Hinrichtungen und ist vergiftbar. Der „Fortune Teller“ ist der Drunk. Gut gewinnt hier vor allem über einen glücklichen Slayer-Schuss (ohne Scarlet Woman sofortiger Sieg).
- Das ist genau das Muster aus Praxistest 1 („ab Nacht 2 keine laufende Info“), nur knapp am Lint `tb-no-repeating-info` vorbei, weil der Undertaker zählt. Ich halte die Variante für böser als z −0,28 – für „experte“ aber noch vertretbar, weil Slayer/Virgin harte Ausstiege bieten.
- **Optionaler Tausch:** Monk → Empath ergibt z **+0,02**, P80. Nur ohne den Empath-Tausch bei `tb-12-einsteiger` (sonst E-SIMILAR); ich ziehe den Einsteiger-Tausch vor.

### Feedback zur Heuristik
- `tb-no-repeating-info` greift nicht, sobald der Undertaker im Spiel ist. Vorschlag für einen Hint: „weder Empath noch Fortune Teller und Poisoner oder Spy im Spiel“, Verschiebung −1 (≈ −0,3 z). Betroffen wären 12-schattenspiel, 14-schuss-im-nebel und 15-wachsame-stadt.

## Regelprüfung (Runde 2)

Prüfer: regel-pruefer · Basis: `git show HEAD -- setups/` (5cb0c00) · Validator `python3 -m botc validate ../setups/trouble-brewing -v`: 0 Fehler, 0 Warnungen, nur Hints.

### tb-12-einsteiger (geändert: Soldier → Empath, Drunk als Chef) – BESTANDEN
| Prüfpunkt | Ergebnis | Beleg |
|---|---|---|
| Verteilung | 7 TF (librarian, investigator, empath, fortuneteller, undertaker, ravenkeeper, virgin) / 2 O / 2 M / 1 D = 12 | [Setup](https://wiki.bloodontheclocktower.com/Setup) |
| Drunk-Scheinrolle | Chef – nicht im Spiel, nicht als Bluff; in bluffs.notes benannt | [Drunk](https://wiki.bloodontheclocktower.com/Drunk) |
| Bluffs | Washerwoman, Mayor, Butler (+Soldier) – gut, nicht im Spiel; Butler bei 2 Outsidern begründet | – |
| Nacht 1 | Poisoner → Librarian → Investigator → Drunk(Chef) → Empath → Fortune Teller ✓ | regeldetails.md |
| Recluse-Registrierung | Investigator, Empath, Fortune Teller, Undertaker, Ravenkeeper – alle im Spiel ✓ | [Recluse](https://wiki.bloodontheclocktower.com/Recluse) |
| rationale | keine veralteten Sätze (Soldier nur im Überarbeitungsvermerk) | – |

### tb-12-heilige-trunkenheit – BESTANDEN
| Befund Runde 1 | Ergebnis | Beleg |
|---|---|---|
| Drunk-Slayer „verrät, wer nicht der Dämon ist“ | behoben: „scheitert immer – auch auf den Dämon – und kann Gut auf eine falsche Fährte führen“ | [Drunk](https://wiki.bloodontheclocktower.com/Drunk) |
| Tip steuerte das Gift | behoben: „Ein vergifteter Saint lässt Gut bei seiner Hinrichtung nicht verlieren.“ | [Saint](https://wiki.bloodontheclocktower.com/Saint) |

Kosmetisch: Die rationale-Zeile ist nach der Korrektur überlang und hat drei Gedankenstriche hintereinander; mit `python -m botc fmt` umbrechen, Einschub besser in Klammern.

### tb-12-schattenspiel – unverändert (nur Metriken) – BESTANDEN
