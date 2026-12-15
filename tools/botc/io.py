"""Kanonisches Schreiben von Setup-Dateien (stabile Reihenfolge, lesbare Blöcke)."""
from __future__ import annotations

from pathlib import Path

import yaml


class _Dumper(yaml.SafeDumper):
    # Keine YAML-Anker/Verweise (&id001/*id001) – jede Variante soll für sich lesbar sein
    def ignore_aliases(self, data):
        return True


def _str(dumper, data: str):
    style = "|" if "\n" in data else None
    return dumper.represent_scalar("tag:yaml.org,2002:str", data, style=style)


def _list(dumper, data: list):
    # Kurze ID-Listen inline ([chef, empath]), Textlisten als Block – gut lesbar im Diff
    flow = all(isinstance(x, str) and " " not in x and len(x) <= 40 for x in data)
    return dumper.represent_sequence("tag:yaml.org,2002:seq", data, flow_style=flow)


def _dict(dumper, data: dict):
    flow = bool(data) and all(not isinstance(v, (dict, list)) and not (isinstance(v, str) and (" " in v or "\n" in v))
                              for v in data.values()) and len(data) <= 3
    return dumper.represent_mapping("tag:yaml.org,2002:map", data.items(), flow_style=flow)


_Dumper.add_representer(str, _str)
_Dumper.add_representer(list, _list)
_Dumper.add_representer(dict, _dict)


def dump(doc: dict) -> str:
    return yaml.dump(doc, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=110)


def write(path: Path, doc: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    header = "# Erzeugt mit dem Setup-Workflow (siehe CLAUDE.md). Kanonisch formatiert via `python -m botc fmt`.\n"
    path.write_text(header + dump(doc), encoding="utf-8")
