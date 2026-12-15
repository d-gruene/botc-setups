"""Kanonisches Schreiben von Setup-Dateien (stabile Reihenfolge, lesbare Blöcke)."""
from __future__ import annotations

from pathlib import Path

import yaml


class _Dumper(yaml.SafeDumper):
    pass


def _str(dumper, data: str):
    style = "|" if "\n" in data else None
    return dumper.represent_scalar("tag:yaml.org,2002:str", data, style=style)


_Dumper.add_representer(str, _str)


def dump(doc: dict) -> str:
    return yaml.dump(doc, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=110, default_flow_style=None)


def write(path: Path, doc: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    header = "# Erzeugt mit dem Setup-Workflow (siehe CLAUDE.md). Kanonisch formatiert via `python -m botc fmt`.\n"
    path.write_text(header + dump(doc), encoding="utf-8")
