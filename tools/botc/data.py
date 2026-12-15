"""Laden der Regel-, Skript- und Konfigurationsdaten."""
from __future__ import annotations

from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
SETUPS = ROOT / "setups"
CONFIG = ROOT / "config" / "generation.yaml"

TEAMS = ("townsfolk", "outsider", "minion", "demon", "traveller")
GOOD_TEAMS = ("townsfolk", "outsider")
EVIL_TEAMS = ("minion", "demon")
WEIGHT_KEYS = ("info", "protection", "utility", "risk", "misinfo", "power", "complexity")


@dataclass(frozen=True)
class Role:
    id: str
    name: str
    team: str
    summary: str
    weights: dict
    wakes_first: bool = False
    wakes_other: bool = False
    night_first: int = 0  # Position in Nacht 1 (0 = wacht nicht)
    night_other: int = 0
    night1_text: str = ""
    outsider_mods: tuple = ()  # z. B. (2,) für Baron, (-1, 1) für Godfather
    requires: str | None = None
    tags: tuple = ()

    @property
    def wiki(self) -> str:
        return "https://wiki.bloodontheclocktower.com/" + self.name.replace(" ", "_")

    def w(self, key: str) -> float:
        return float(self.weights.get(key, 0))


@dataclass
class Script:
    id: str
    name: str
    short: str
    level: str
    min_recommended_players: int
    wiki: str
    recommended_travellers: list
    roles: dict = field(default_factory=dict)
    lints: list = field(default_factory=list)

    def by_team(self, team: str) -> list[Role]:
        return [r for r in self.roles.values() if r.team == team]

    def role(self, rid: str) -> Role:
        return self.roles[rid]


@lru_cache(maxsize=None)
def load_counts() -> dict:
    raw = yaml.safe_load((DATA / "rules" / "player-counts.yaml").read_text(encoding="utf-8"))
    raw["distribution"] = {int(k): v for k, v in raw["distribution"].items()}
    return raw


def base_distribution(players: int) -> dict:
    counts = load_counts()
    core = min(players, counts["max_core_players"])
    dist = dict(counts["distribution"][core])
    dist["travellers"] = max(0, players - counts["max_core_players"])
    return dist


@lru_cache(maxsize=None)
def load_config() -> dict:
    return yaml.safe_load(CONFIG.read_text(encoding="utf-8"))


def script_ids() -> list[str]:
    return sorted(p.name for p in (DATA / "scripts").iterdir() if (p / "script.yaml").exists())


@lru_cache(maxsize=None)
def load_script(script_id: str) -> Script:
    folder = DATA / "scripts" / script_id
    raw = yaml.safe_load((folder / "script.yaml").read_text(encoding="utf-8"))
    meta = raw["script"]
    s = Script(
        id=meta["id"],
        name=meta["name"],
        short=meta["short"],
        level=meta["level"],
        min_recommended_players=meta["min_recommended_players"],
        wiki=meta["wiki"],
        recommended_travellers=list(meta.get("recommended_travellers", [])),
    )
    for r in raw["roles"]:
        if r["team"] not in TEAMS:
            raise ValueError(f"{script_id}: unbekanntes Team {r['team']} bei {r['id']}")
        wakes = r.get("wakes", {})
        s.roles[r["id"]] = Role(
            id=r["id"],
            name=r["name"],
            team=r["team"],
            summary=r["summary"],
            weights=r.get("weights", {}),
            wakes_first=bool(wakes.get("first")),
            wakes_other=bool(wakes.get("other")),
            night_first=int(r.get("night", {}).get("first", 0)),
            night_other=int(r.get("night", {}).get("other", 0)),
            night1_text=r.get("night1_text", ""),
            outsider_mods=tuple(r.get("setup", {}).get("outsiders", ())),
            requires=r.get("requires"),
            tags=tuple(r.get("tags", ())),
        )
    lint_file = folder / "lints.yaml"
    if lint_file.exists():
        s.lints = yaml.safe_load(lint_file.read_text(encoding="utf-8")).get("lints", [])
    return s


def calibration_path(script_id: str) -> Path:
    return DATA / "scripts" / script_id / "calibration.json"
