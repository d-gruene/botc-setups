# Block-Bericht Bad Moon Rising 06–10

## Balance-Kritik

Kennzahlen (`python -m botc score ../setups/bad-moon-rising`), Urteile je Variante:

| Variante | z | Komplexität | Urteil |
|---|---|---|---|
| bmr-06-einsteiger | +0,34 | P4 | OK MIT ANMERKUNGEN |
| bmr-06-giftiger-tee | −0,04 | P42 | ÜBERARBEITEN (Pacifist → Chambermaid) |
| bmr-07-einsteiger | +0,41 | P25 | OK MIT ANMERKUNGEN |
| bmr-07-patenonkel | +0,06 | P55 | ÜBERARBEITEN (Minstrel → Chambermaid, z=−0,11) |
| bmr-07-puppenspieler | +0,58 | P81 | OK MIT ANMERKUNGEN |
| bmr-08-almanach | −1,99 | P14 | OK MIT ANMERKUNGEN (Begründung schärfen) |
| bmr-08-giftige-geruechte | −0,04 | P61 | OK MIT ANMERKUNGEN (Minstrel → Chambermaid, z=−0,21) |
| bmr-08-wahnsinn | −0,21 | P61 | OK MIT ANMERKUNGEN |
| bmr-09-einsteiger | +0,37 | P20 | ÜBERARBEITEN (Mastermind → Assassin, Professor → Chambermaid, z=+0,37) |
| bmr-09-doppelgaenger | −0,01 | P43 | ÜBERARBEITEN (lunatic_as → shabaloth, z=−0,01) |
| bmr-09-blutbad | −0,20 | P87 | OK MIT ANMERKUNGEN |
| bmr-10-einsteiger | +0,34 | P39 | ÜBERARBEITEN (Mastermind → Assassin, z=+0,34) |
| bmr-10-narrenschiff | +0,02 | P39 | OK MIT ANMERKUNGEN |
| bmr-10-paten-und-patienten | −0,31 | P69 | ÜBERARBEITEN (Innkeeper → Chambermaid, z=−0,64) |

Alle Tauschwerte an Kopien in `/tmp` gerechnet; Details in den Einzelberichten.

### 6er-Varianten (bmr-small-count)
Spielbar, aber nur die Einsteiger-Variante in der jetzigen Form. Der Giftige Tee hat mit einer einzigen
Nacht-1-Info zu wenig Substanz; Schutzrollen ohne Info verlängern nur das Raten. In Teensyville kennen
sich Minion und Dämon nicht – Devil's Advocate und Mastermind verlieren dadurch viel, was die Heuristik
nicht abbildet.

### Abwechslung über 6–10
- **Mastermind 7 von 14** (06-tee, 07-puppen, 08-wahnsinn, 09-einst, alle drei 10er). In 10 hat jede
  Variante einen Mastermind – zu eintönig, und er ist für Einsteiger (09, 10) die falsche Wahl.
- **Courtier 8 von 14, Minstrel 5, beide zusammen 4×** (07-einst, 07-pate, 08-geruechte, 09-blutbad).
  Der Courtier ist der stärkste Einzelhebel von Gut in BMR; seine Dauerpräsenz macht Spiele gleichförmig
  („Wer ist der Courtier?“). Mehrere Tauschvorschläge ersetzen deshalb den Minstrel durch die
  Chambermaid.
- **Dämonen:** Zombuul 4, Pukka 5, Po 4, Shabaloth 1. Pukka doppelt in 10, Shabaloth nur in 09 –
  gewollt bei ≤ 8, aber ab 9 darf er öfter vorkommen (Vorschlag: 10-paten oder ein künftiges 10er).
- **Lunatic 3×, davon 2× als Zombuul hinter einem Po** (08-wahnsinn, 09-doppelgaenger) – direkt
  benachbarte Wiederholung. 09 hat in zwei von drei Varianten einen Lunatic.
- **Info-Armut als Muster:** 06-tee (1 Info), 07-pate (0), 09-blutbad (1), 10-paten (1). Der Designer
  ersetzt Info gern durch Schutz – das ist in BMR genau falsch, weil viel Schutz + wenig Info zähe
  Ratespiele erzeugt.
- **Bluff-Hinweise Fool für den Zombuul** (06-einsteiger, 08-almanach): Der Scheintod wird als Tod
  verkündet – ein Fool-Claim entlarvt den Zombuul. Korrigieren.

### Feedback zur Heuristik
1. **Info ist nicht durch Schutz/Utility ersetzbar.** Vorschlag: Lint `bmr-low-info` für *alle*
   Schwierigkeiten (echte Info-Rollen Grandmother/Chambermaid/Gambler/Gossip/Exorcist ≤ 1 → shift −1).
   Betroffen: 06-tee, 07-pate, 09-blutbad, 10-paten – alle derzeit „ausgeglichen“.
2. **Tea Lady info: 1 → 0** (sie liefert keine Info; ggf. protection 2 → 3).
3. **Godfather-Power hängt an Outsider-Tagestoden.** Mit nur einem Tinker (10-paten, 07-pate) ist er
   nahezu leer. Vorschlag: power 2 + Lint mit shift +0,5, wenn ≤ 1 Outsider im Spiel.
4. **Almanach-Anker:** Selbst mit Tea Lady 0, Moonchild-Risiko 1 und Godfather 2 (neu geeicht in einer
   Kopie) liegt das Almanach-Setup bei z=−1,41. „Tinker/Moonchild zu streng“ erklärt die Lücke nicht;
   eher ist das Einsteiger-Profil (an TB geeicht) für BMR zu eng. Vorschlag: skriptspezifisches
   Einsteiger-Profil für BMR (z. B. −1,5 … +1,0) statt Quittierung im Einzelfall.
5. **Synergie Zombuul + Hinrichtungsretter** (Devil's Advocate, Pacifist): Rettung = Tag ohne Tod =
   Zombuul-Kill. Lint mit shift −0,5 vorschlagen.
6. **Goon ohne gute Wähler:** Wählt keine gute Rolle nachts Spieler (08-geruechte), wird der Goon sicher
   böse. Lint-Idee: Goon ohne Sailor/Innkeeper/Chambermaid/Gambler/Exorcist → shift −0,5.
7. **Teensyville-Minions:** DA und Mastermind ohne Dämon-Info sind schwächer; ein shift +0,5 bei
   ≤ 6 Spielern für diese beiden wäre zu prüfen.
