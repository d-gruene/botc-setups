"""Statische Webseite für GitHub Pages (nur Inhalte aus main werden veröffentlicht)."""
from __future__ import annotations

import html
from pathlib import Path

from .balance import lean_label, metrics
from .data import SETUPS, load_script, script_ids
from .validate import load_file

CSS = """
:root{--bg:#14110f;--card:#1f1a17;--ink:#efe6dc;--mute:#a89a8c;--good:#6ea8fe;--out:#7fd1c7;--min:#f08c6c;--dem:#e0485a;--acc:#c9a227}
*{box-sizing:border-box}body{margin:0;font:16px/1.5 system-ui,-apple-system,Segoe UI,sans-serif;background:var(--bg);color:var(--ink)}
header{padding:2rem 1.25rem 1rem;max-width:1100px;margin:auto}h1{font-family:Georgia,serif;margin:.2rem 0}
main{max-width:1100px;margin:auto;padding:0 1.25rem 4rem}a{color:var(--acc)}
nav.counts{display:flex;flex-wrap:wrap;gap:.4rem;margin:1rem 0}nav.counts a{padding:.25rem .6rem;border:1px solid #3a322c;border-radius:999px;text-decoration:none}
section.count{margin-top:2.5rem}h2{font-family:Georgia,serif;border-bottom:1px solid #3a322c;padding-bottom:.3rem}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:1rem}
.card{background:var(--card);border:1px solid #2e2723;border-radius:12px;padding:1rem}
.card h3{margin:.1rem 0 .4rem;font-size:1.1rem}.meta{color:var(--mute);font-size:.85rem}
.badge{display:inline-block;font-size:.75rem;padding:.05rem .5rem;border-radius:999px;border:1px solid currentColor;margin-right:.3rem}
.einsteiger{color:#8fd18f}.fortgeschritten{color:#e6c35c}.experte{color:#f08c6c}
ul.roles{list-style:none;padding:0;margin:.6rem 0}ul.roles li{margin:.15rem 0}
.t-townsfolk{color:var(--good)}.t-outsider{color:var(--out)}.t-minion{color:var(--min)}.t-demon{color:var(--dem)}
details{margin-top:.5rem}summary{cursor:pointer;color:var(--acc)}p,li{font-size:.92rem}
footer{color:var(--mute);font-size:.8rem;text-align:center;padding:2rem}
"""

LABEL = {"townsfolk": "Townsfolk", "outsider": "Outsider", "minion": "Minion", "demon": "Dämon"}


def e(x) -> str:
    return html.escape(str(x))


def page(title: str, body: str) -> str:
    return (f"<!DOCTYPE html><html lang='de'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>{e(title)}</title><style>{CSS}</style></head><body>{body}"
            "<footer>Inoffizielles Fan-Projekt. Blood on the Clocktower © The Pandemonium Institute. "
            "Rollentexte bitte im offiziellen Almanach bzw. Wiki nachlesen.</footer></body></html>")


def role_li(script, rid: str, extra: str = "") -> str:
    r = script.role(rid)
    return f"<li class='t-{r.team}'><a class='t-{r.team}' href='{e(r.wiki)}'>{e(r.name)}</a>{extra} <span class='meta'>– {e(r.summary)}</span></li>"


def card(script, s) -> str:
    m = metrics(script, s)
    lis = []
    for rid in s.in_play:
        extra = ""
        if rid == "drunk" and s.drunk_as:
            extra = f" <span class='meta'>(glaubt: {e(script.role(s.drunk_as).name)})</span>"
        if rid == "lunatic" and s.lunatic_as:
            extra = f" <span class='meta'>(glaubt: {e(script.role(s.lunatic_as).name)})</span>"
        lis.append(role_li(script, rid, extra))
    bl = ", ".join(e(script.role(b).name) for b in s.bluffs.get("recommended", []))
    notes = s.storyteller_notes
    def ul(items):
        return "<ul>" + "".join(f"<li>{e(i)}</li>" for i in items or []) + "</ul>"
    trav = ""
    if (s.travellers or {}).get("count"):
        t = s.travellers
        trav = (f"<details><summary>Traveller ({t['count']})</summary><p>Pool: "
                + ", ".join(e(script.role(x).name) if x in script.roles else e(x) for x in t.get("pool", []))
                + f" – höchstens {t.get('evil_max', 0)} böse.</p><p>{e(t.get('notes', ''))}</p></details>")
    return (f"<article class='card' id='{e(s.id)}'><span class='badge {e(s.difficulty)}'>{e(s.difficulty)}</span>"
            f"<span class='meta'>{e(s.status)}</span><h3>{e(s.title)}</h3>"
            f"<div class='meta'>Balance {m['balance_z']:+.2f} ({lean_label(m['balance_z'])}) · Komplexität P{m['complexity_pct']}</div>"
            f"<ul class='roles'>{''.join(lis)}</ul><p><b>Demon-Bluffs:</b> {bl}</p>"
            f"<details><summary>Begründung</summary><p>{e(s.rationale)}</p></details>"
            f"<details><summary>Bluff-Hinweise</summary><p>{e(s.bluffs.get('notes', ''))}</p></details>"
            f"<details><summary>Storyteller-Notizen</summary><b>Erste Nacht</b>{ul(notes.get('first_night'))}"
            f"<b>Aufpassen</b>{ul(notes.get('watch_out'))}<b>Tipps</b>{ul(notes.get('tips'))}</details>{trav}</article>")


def build(out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    links = []
    for sid in script_ids():
        folder = SETUPS / sid
        files = sorted(folder.glob("*-spieler.yaml")) if folder.exists() else []
        if not files:
            continue
        script = load_script(sid)
        nav, sections = [], []
        for f in files:
            doc, setups = load_file(f)
            n = doc["players"]
            nav.append(f"<a href='#p{n}'>{n}</a>")
            sections.append(f"<section class='count' id='p{n}'><h2>{n} Spieler</h2><div class='grid'>"
                            + "".join(card(script, s) for s in setups) + "</div></section>")
        body = (f"<header><a href='index.html'>← Übersicht</a><h1>{e(script.name)}</h1>"
                f"<nav class='counts'>{''.join(nav)}</nav></header><main>{''.join(sections)}</main>")
        (out / f"{sid}.html").write_text(page(script.name, body), encoding="utf-8")
        links.append(f"<li><a href='{sid}.html'>{e(script.name)}</a> – {len(files)} Spielerzahlen</li>")
    body = ("<header><h1>Blood on the Clocktower – Setups</h1><p>KI-gestützt erzeugte, regelgeprüfte und von Menschen "
            "reviewte Setups. Nur freigegebene Inhalte aus <code>main</code> erscheinen hier.</p></header>"
            f"<main><ul>{''.join(links) or '<li>Noch keine Setups.</li>'}</ul></main>")
    (out / "index.html").write_text(page("BotC Setups", body), encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")
