"""Übersetzungen der Freitexte (Setups und Rollen-Zusammenfassungen) für die Webseite.

Quelle ist immer der deutsche Text. Übersetzungen liegen in Begleitdateien:

- ``setups/<skript>/<NN>-spieler.en.yaml``   – je Variante und Feld
- ``data/scripts/<skript>/script.en.yaml``   – Rollen-Zusammenfassungen

Jedes Feld trägt ``src``, einen Fingerabdruck des deutschen Originals. Ändert sich das Original,
ist die Übersetzung veraltet. ``python -m botc i18n sync`` legt fehlende Felder an und leert
veraltete (der alte Text bleibt als ``previous`` zur Orientierung stehen). Ein Feld gilt erst als
übersetzt, wenn ``en`` gefüllt und ``previous`` entfernt ist – das prüfen die Tests.
"""
from __future__ import annotations

import hashlib
import re
from functools import lru_cache
from pathlib import Path

import yaml

from .data import DATA, load_script
from .io import dump
from .model import Setup

LANG = "en"
LIST_FIELDS = ("first_night", "watch_out", "tips")
_LANG_SUFFIX = re.compile(r"\.[a-z]{2}\.yaml$")


def is_translation_file(path: Path) -> bool:
    return bool(_LANG_SUFFIX.search(path.name))


def fingerprint(value) -> str:
    """Kurzer Fingerabdruck (10 Hex-Zeichen). Wird beim Vergleich per str() gelesen, damit ein rein
    numerischer Wert, den YAML ohne Anführungszeichen als Zahl lädt, trotzdem passt."""
    text = "\n".join(value) if isinstance(value, list) else str(value or "")
    return hashlib.sha1(text.strip().encode("utf-8")).hexdigest()[:10]


# ---------------------------------------------------------------- Quellen

def setup_sources(s: Setup) -> dict:
    """Alle übersetzbaren Felder einer Variante (nur nicht-leere)."""
    out = {"title": s.title, "rationale": s.rationale, "bluff_notes": (s.bluffs or {}).get("notes", "")}
    trav = (s.travellers or {}).get("notes", "")
    if trav:
        out["traveller_notes"] = trav
    notes = s.storyteller_notes or {}
    for key in LIST_FIELDS:
        if notes.get(key):
            out[key] = list(notes[key])
    return {k: v for k, v in out.items() if v}


def role_sources(script_id: str) -> dict:
    return {rid: r.summary for rid, r in load_script(script_id).roles.items() if r.summary}


# ---------------------------------------------------------------- Dateien

def translation_path(setup_file: Path, lang: str = LANG) -> Path:
    return setup_file.with_name(setup_file.name.removesuffix(".yaml") + f".{lang}.yaml")


def role_translation_path(script_id: str, lang: str = LANG) -> Path:
    return DATA / "scripts" / script_id / f"script.{lang}.yaml"


def load(path: Path) -> dict:
    if not path.exists():
        return {}
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


HEADER = ("# Englische Übersetzung von {src} – Quelle ist der deutsche Text.\n"
          "# Pflege: `python -m botc i18n sync` legt fehlende Felder an und leert veraltete (src = Fingerabdruck\n"
          "# des deutschen Originals). Danach `en` ausfüllen und `previous` löschen. Nicht `src` von Hand ändern.\n")


def _sync_entries(sources: dict, existing: dict) -> tuple[dict, int]:
    """Gleicht {feld: quelle} mit vorhandenen Einträgen ab. Rückgabe: (neue Einträge, Anzahl offener Felder)."""
    out, todo = {}, 0
    for key, src in sources.items():
        fp = fingerprint(src)
        old = existing.get(key) or {}
        if str(old.get("src")) == fp:
            entry = dict(old)
        else:
            entry = {"src": fp, "en": [] if isinstance(src, list) else ""}
            if old.get("en"):
                entry["previous"] = old["en"]
        out[key] = entry
        if not entry.get("en") or "previous" in entry:
            todo += 1
    return out, todo


def sync_setup_file(setup_file: Path, setups: list[Setup]) -> int:
    path = translation_path(setup_file)
    existing = load(path).get("variants", {})
    variants, todo = {}, 0
    for s in setups:
        entries, n = _sync_entries(setup_sources(s), existing.get(s.id, {}))
        variants[s.id] = entries
        todo += n
    path.write_text(HEADER.format(src=setup_file.name) + dump({"variants": variants}), encoding="utf-8")
    return todo


def sync_roles(script_id: str) -> int:
    path = role_translation_path(script_id)
    entries, todo = _sync_entries(role_sources(script_id), load(path).get("roles", {}))
    path.write_text(HEADER.format(src="script.yaml (Rollen-Zusammenfassungen)") + dump({"roles": entries}),
                    encoding="utf-8")
    return todo


# ---------------------------------------------------------------- Prüfung und Zugriff

def _problems(sources: dict, entries: dict, where: str) -> list[str]:
    out = []
    for key, src in sources.items():
        entry = entries.get(key)
        label = f"{where}.{key}"
        if not entry:
            out.append(f"{label}: fehlt")
        elif str(entry.get("src")) != fingerprint(src):
            out.append(f"{label}: veraltet (deutscher Text geändert)")
        elif "previous" in entry:
            out.append(f"{label}: 'previous' noch vorhanden – Übersetzung prüfen und Feld löschen")
        elif not entry.get("en"):
            out.append(f"{label}: leer")
        elif isinstance(src, list) and len(entry["en"]) != len(src):
            out.append(f"{label}: {len(entry['en'])} statt {len(src)} Einträge")
    return out


def check_setup_file(setup_file: Path, setups: list[Setup]) -> list[str]:
    variants = load(translation_path(setup_file)).get("variants", {})
    out = []
    for s in setups:
        out += _problems(setup_sources(s), variants.get(s.id, {}), s.id)
    return out


def check_roles(script_id: str) -> list[str]:
    return _problems(role_sources(script_id), load(role_translation_path(script_id)).get("roles", {}), script_id)


def _valid(src, entry: dict | None):
    if not entry or str(entry.get("src")) != fingerprint(src) or "previous" in entry or not entry.get("en"):
        return None
    if isinstance(src, list) and len(entry["en"]) != len(src):
        return None
    return entry["en"]


def setup_texts(setup_file: Path, s: Setup) -> dict:
    """Gültige englische Texte einer Variante ({feld: text}); veraltete/fehlende fehlen im Ergebnis."""
    entries = load(translation_path(setup_file)).get("variants", {}).get(s.id, {})
    return {k: v for k, src in setup_sources(s).items() if (v := _valid(src, entries.get(k))) is not None}


@lru_cache(maxsize=None)
def role_texts(script_id: str) -> dict:
    entries = load(role_translation_path(script_id)).get("roles", {})
    return {rid: v for rid, src in role_sources(script_id).items() if (v := _valid(src, entries.get(rid))) is not None}
