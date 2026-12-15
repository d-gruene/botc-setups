"""Datenmodell eines Setups (eine Variante in einer Setup-Datei)."""
from __future__ import annotations

from dataclasses import dataclass, field

DIFFICULTIES = ("einsteiger", "fortgeschritten", "experte")
STATUSES = ("entwurf", "geprueft", "freigegeben")


@dataclass
class Setup:
    script: str
    players: int
    id: str = ""
    title: str = ""
    difficulty: str = ""
    status: str = "entwurf"
    townsfolk: list = field(default_factory=list)
    outsiders: list = field(default_factory=list)
    minions: list = field(default_factory=list)
    demon: str = ""
    drunk_as: str | None = None
    lunatic_as: str | None = None
    travellers: dict = field(default_factory=dict)
    bluffs: dict = field(default_factory=dict)
    rationale: str = ""
    storyteller_notes: dict = field(default_factory=dict)
    acknowledged_lints: list = field(default_factory=list)
    sources: list = field(default_factory=list)
    metrics: dict = field(default_factory=dict)
    raw: dict = field(default_factory=dict, repr=False)

    @property
    def in_play(self) -> list[str]:
        return [*self.townsfolk, *self.outsiders, *self.minions, *([self.demon] if self.demon else [])]

    @property
    def acknowledged_ids(self) -> set[str]:
        out = set()
        for a in self.acknowledged_lints:
            out.add(a["id"] if isinstance(a, dict) else str(a))
        return out

    @classmethod
    def from_variant(cls, script: str, players: int, v: dict) -> "Setup":
        ch = v.get("characters", {}) or {}
        return cls(
            script=script,
            players=players,
            id=v.get("id", ""),
            title=v.get("title", ""),
            difficulty=v.get("difficulty", ""),
            status=v.get("status", "entwurf"),
            townsfolk=list(ch.get("townsfolk") or []),
            outsiders=list(ch.get("outsiders") or []),
            minions=list(ch.get("minions") or []),
            demon=ch.get("demon") or "",
            drunk_as=v.get("drunk_as"),
            lunatic_as=v.get("lunatic_as"),
            travellers=v.get("travellers") or {},
            bluffs=v.get("bluffs") or {},
            rationale=v.get("rationale") or "",
            storyteller_notes=v.get("storyteller_notes") or {},
            acknowledged_lints=v.get("acknowledged_lints") or [],
            sources=v.get("sources") or [],
            metrics=v.get("metrics") or {},
            raw=v,
        )

    @classmethod
    def bare(cls, script: str, players: int, roles_by_team: dict, demon: str, difficulty: str = "") -> "Setup":
        return cls(
            script=script,
            players=players,
            difficulty=difficulty,
            townsfolk=list(roles_by_team.get("townsfolk", [])),
            outsiders=list(roles_by_team.get("outsider", [])),
            minions=list(roles_by_team.get("minion", [])),
            demon=demon,
        )
