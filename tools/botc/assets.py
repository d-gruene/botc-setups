"""Abruf von Rollennamen-Übersetzungen und Token-Bild-URLs aus offiziellen Quellen.

- Deutsche Namen: offizielles Übersetzungsportal von TPI (Weblate, translation.botc.app),
  Komponente "game-content", Kontext ``roles.<id>.name``.
- Token-Bilder: offizielles Wiki (MediaWiki-API), Datei ``File:Icon_<id>.png``.
  Die Bilder werden NICHT heruntergeladen, die Seite bindet sie nur per URL ein
  (Grafiken © The Pandemonium Institute).

Ergebnis wird in ``data/i18n/<lang>.yaml`` und ``data/icons.yaml`` geschrieben und committet,
damit der Seiten-Build ohne Netzzugriff läuft.
"""
from __future__ import annotations

import datetime as dt
import json
import urllib.parse
import urllib.request

import yaml

from .data import DATA, load_script, script_ids

WEBLATE = "https://translation.botc.app/api/translations/botc-app/game-content/{lang}/units/"
WIKI_API = "https://wiki.bloodontheclocktower.com/api.php"
UA = {"User-Agent": "botc-setups-asset-fetcher/1.0"}

I18N_DIR = DATA / "i18n"
ICONS_FILE = DATA / "icons.yaml"


def _get_json(url: str) -> dict:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def all_role_ids() -> list[str]:
    ids: list[str] = []
    for sid in script_ids():
        for rid in load_script(sid).roles:
            if rid not in ids:
                ids.append(rid)
    return ids


def fetch_names(lang: str, ids: list[str]) -> dict:
    out = {}
    for rid in ids:
        q = urllib.parse.urlencode({"q": f"context:roles.{rid}.name"})
        res = _get_json(f"{WEBLATE.format(lang=lang)}?{q}")["results"]
        hit = next((r for r in res if r["context"] == f"roles.{rid}.name"), None)
        if hit and hit["translated"] and hit["target"] and hit["target"][0].strip():
            out[rid] = {"name": hit["target"][0].strip(), "approved": bool(hit["approved"])}
    return out


def fetch_icons(ids: list[str]) -> dict:
    out = {}
    for i in range(0, len(ids), 40):  # MediaWiki erlaubt bis zu 50 Titel je Anfrage
        chunk = ids[i:i + 40]
        titles = "|".join(f"File:Icon_{rid}.png" for rid in chunk)
        q = urllib.parse.urlencode({"action": "query", "titles": titles, "prop": "imageinfo",
                                    "iiprop": "url", "format": "json"})
        pages = _get_json(f"{WIKI_API}?{q}")["query"]["pages"].values()
        for p in pages:
            info = p.get("imageinfo")
            if not info:
                continue
            rid = p["title"].removeprefix("File:Icon ").removesuffix(".png").replace(" ", "_")
            out[rid] = info[0]["url"]
    return out


def fetch(lang: str = "de") -> tuple[dict, dict]:
    ids = all_role_ids()
    today = dt.date.today().isoformat()
    names = fetch_names(lang, ids)
    I18N_DIR.mkdir(parents=True, exist_ok=True)
    header = (f"# Rollennamen ({lang}) – automatisch abgerufen mit `python -m botc fetch-assets` am {today}.\n"
              f"# Quelle: offizielles Übersetzungsportal https://translation.botc.app/projects/botc-app/game-content/{lang}/\n"
              "# approved: false = im Portal noch nicht freigegeben. Nicht von Hand ändern, neu abrufen.\n")
    (I18N_DIR / f"{lang}.yaml").write_text(
        header + yaml.safe_dump({"roles": names}, allow_unicode=True, sort_keys=True), encoding="utf-8")
    icons = fetch_icons(ids)
    header = (f"# Token-Bild-URLs – automatisch abgerufen mit `python -m botc fetch-assets` am {today}.\n"
              "# Quelle: https://wiki.bloodontheclocktower.com (MediaWiki-API). Grafiken © The Pandemonium Institute;\n"
              "# die Seite bindet sie nur per URL ein, sie liegen nicht im Repository.\n")
    ICONS_FILE.write_text(header + yaml.safe_dump({"icons": icons}, sort_keys=True), encoding="utf-8")
    missing_n = [r for r in ids if r not in names]
    missing_i = [r for r in ids if r not in icons]
    return {"missing_names": missing_n, "missing_icons": missing_i}, {"names": len(names), "icons": len(icons)}
