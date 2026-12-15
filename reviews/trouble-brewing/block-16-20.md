# Balance-Kritik – Block Trouble Brewing 16–20

Alle Werte: `cd tools && python3 -m botc score ../setups/trouble-brewing`; Tauschvorschläge an Kopien in `/tmp`
mit `python3 -m botc validate` durchgerechnet (Fehler nur bei Metriken/Nacht-1-Liste der Kopie, die der Designer nachzieht).

## Urteile

| Datei | Einsteiger | Fortgeschritten | Experte |
|---|---|---|---|
| 16 | OK (+1,35) | OK MIT ANM. (+0,35) | OK MIT ANM. (−0,98) |
| 17 | OK MIT ANM. (+0,85) | OK (+0,35) | **ÜBERARBEITEN** (−0,98) |
| 18 | OK MIT ANM. (+1,01) | OK MIT ANM. (+0,02) | OK MIT ANM. (−0,98) |
| 19 | OK (+1,35) | OK MIT ANM. (+0,35) | **ÜBERARBEITEN** (−0,98) |
| 20 | OK MIT ANM. (+1,18) | **ÜBERARBEITEN** (+0,18) | OK MIT ANM. (−0,98) |

## Abwechslung

**Befund:** Zu eintönig – aber zum Teil zwangsläufig.
- Bei 15er-Kern sind drei von vier Minions im Spiel. Ohne Baron gibt es **genau eine** Kombination
  (Poisoner + Spy + Scarlet Woman). Jede Baron-Kombination erzwingt alle vier Outsider, also auch den Saint –
  damit ist Baron für Einsteiger ausgeschlossen (`tb-early-end-beginner`), und Baron + Spy löst immer `tb-spy-saint` aus.
  Die Einsteiger-Wiederholung ist also unvermeidbar; Abwechslung muss dort aus Townsfolk/Outsidern/Travellern kommen (gelingt: B+R, R+D, B+D wechseln).
- **Fortgeschritten** ist unnötig gleich: 5× Recluse + Drunk, 4× Drunk-als-Empath, 5× Slayer + Virgin + Mayor.
- **Experte** ist fünfmal derselbe Kern: Baron + Poisoner + Scarlet Woman, Empath + FT + Undertaker + Mayor, nie Slayer.
  16 und 18 unterscheiden sich in einer Rolle (Monk ↔ Virgin) bei gleicher Drunk-Scheinrolle.

**Konkrete Tauschvorschläge (alle validiert, Profil eingehalten):**

| Variante | Tausch | z vorher → nachher | Kompl. |
|---|---|---|---|
| tb-17-bankett-des-barons | Poisoner → **Spy** (Baron+Spy+SW), `tb-spy-saint` quittieren, Spy in Nacht 1 | −0,98 → −0,98 | P63 |
| tb-19-barons-hofstaat | Monk → **Slayer**, `drunk_as: monk` (statt Virgin), Bluffs librarian/ravenkeeper/soldier | −0,98 → −0,98 | P63 |
| tb-19-barons-hofstaat (Alt. B) | Baron+**Spy**+SW statt Poisoner (nur falls 17 es nicht bekommt) | −0,98 → −0,81 | P63 |
| tb-20-stadt-der-helden | Soldier → **Undertaker** (Bluffs washerwoman/investigator/soldier) | +0,18 → +0,35 | P63 |
| tb-19-maskenball | `drunk_as: investigator` (Bluffs empath/chef/ravenkeeper) | +0,35 → +0,52 | P63 |
| tb-16-lange-schatten | `drunk_as: monk` (Bluffs empath/soldier/librarian) | +0,35 → +0,52 | P63 |
| tb-18-jaeger-und-gejagte | Recluse → Butler (Bluff butler → recluse) | +0,02 → +0,35 | **P22** (P-COMPLEXITY quittieren) |
| tb-17-einsteiger | Recluse → Butler (Bluffs ravenkeeper/mayor/recluse) | +0,85 → +1,18 | P2 |

Verworfen: Baron + Poisoner + Spy (19) → z −1,48, Komplexität P94 – Profilrand, ohne Scarlet Woman zu spitz.
Verworfen: Fortgeschritten ohne Drunk (Butler + Recluse) → z +0,85…+1,51, außerhalb Profil.

## Traveller

- Anzahl/Obergrenze sind regelkonform und vorsichtig (16–17: 0 böse, 18–20: max. 1; Richtwert wäre bis 2).
- Für **Einsteiger** empfehle ich durchgängig `evil_max: 0`: Ein böser Traveller kennt den Dämon und bringt
  Exil-/Gesinnungsregeln mit – das ist für Neulinge mehr Last als Balance-Gewinn. Bei 19 kann der Pool auf vier verkleinert werden (Thief raus); bei 20 ist der Pool zwangsläufig komplett.
- In den Experten-Varianten verstärkt ein böser Gunslinger/Thief den ohnehin bösen Baron-Kern. Vertretbar, sollte aber im Text als Verschiebung zu Böse benannt werden.
- Der Pool ist in allen 15 Varianten identisch – kein Balance-Problem, aber ein verschenkter Hebel für Abwechslung.

## Feedback zur Heuristik

1. **Traveller fehlen komplett.** z ist für 16 und 19 identisch, `evil_max` geht nicht ein. Vorschlag: Shift pro möglichem bösen Traveller (z. B. −0,5 roh) oder Hinweis-Lint für Einsteiger mit `evil_max > 0`.
2. **Komplexität ist bei 15er-Kern zu grob:** Es gibt praktisch nur die Stufen P2/P22/P63/P94. Townsfolk haben fast alle Komplexität 1, nur Mayor (2) und Recluse (2) heben die Stufe – deshalb stehen Mayor in allen zehn Fortgeschrittenen/Experten-Varianten und Recluse in allen fünf Fortgeschrittenen. Die Profilgrenze wirkt als „Mayor/Recluse-Pflicht“. Vorschlag: Komplexität für Spy/Virgin/Slayer/Drunk-Scheinrolle feiner gewichten oder das Profil ab 13 Spielern auf Rohwerte statt Perzentile stützen.
3. **Spy kennt die Werkzeuge:** Spy + Slayer und Spy + Mayor sind nicht als Lint erfasst, Spy + Soldier/Ravenkeeper schon. Das macht Varianten wie tb-20-stadt-der-helden (+0,18) zu freundlich. Vorschlag: Hint-Lint `tb-spy-slayer` (−0,5).
4. **`tb-spy-saint` (−1,5) ist für große Runden vermutlich zu hoch:** Ab ~13 Spielern claimt der Saint fast immer früh öffentlich, das Spy-Wissen bringt dann wenig. Vorschlag: Shift nach Spielerzahl staffeln (≤9: −1,5, ≥13: −0,75).
5. **Baron ~2 z böser:** In 15er-Runden mit Travellern hat Gut mehr Hinrichtungen und Zeit; ich halte die Experten-Varianten (−0,98) für eher ausgeglichener, als die Zahl sagt – der Saint bleibt aber eine ständige Mine. Ohne Daten aus echten Runden nicht entscheidbar; Baron-Runden ab 13 Spielern bevorzugt protokollieren.
