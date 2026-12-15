---
name: setups-pruefen
description: Prüft vorhandene Setup-Dateien erneut (Validierung, Regelprüfung, Balance-Kritik), z. B. nach Review-Kommentaren im PR oder nach Änderungen an Gewichten/Lints.
---

# Setups prüfen

1. `cd tools && python -m botc calibrate` nur, wenn sich `script.yaml`-Gewichte oder `lints.yaml` geändert haben.
2. `python -m botc fmt <pfade>` (Metriken aktualisieren) und `python -m botc validate <pfade>`.
3. Für jede betroffene Datei: Agenten `regel-pruefer` und `balance-kritiker` mit frischem Kontext.
4. PR-Kommentare des Nutzers: jeden Kommentar als Auftrag an `setup-designer` geben, danach Schritt 2–3.
   Im PR auf jeden Kommentar antworten, was geändert wurde.
5. Status nur zwischen `entwurf` und `geprueft` ändern – nie `freigegeben`.
6. Wurden Freitexte geändert: `python -m botc i18n sync <pfade>` und Agent `uebersetzer` für die veralteten
   Felder (`previous`); danach `python -m botc i18n check <pfade>`.
