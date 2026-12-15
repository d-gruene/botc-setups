"""Statische Webseite für GitHub Pages (nur Inhalte aus main werden veröffentlicht).

Rollennamen werden zweisprachig ausgegeben (Englisch = offizielle Namen aus data/scripts,
Deutsch = data/i18n/de.yaml); ein Umschalter blendet per CSS eine Sprache aus.
Token-Bilder werden nur per URL aus dem offiziellen Wiki eingebunden (data/icons.yaml);
fehlt ein Bild oder lädt es nicht, bleibt ein Plättchen mit Initialen stehen.
"""
from __future__ import annotations

import html
import re
from functools import lru_cache
from pathlib import Path

import yaml

from .balance import lean_label, metrics
from .data import DATA, SETUPS, load_config, load_script, script_ids
from .validate import load_file

LANGS = ("de", "en")
DEFAULT_LANG = "de"
TEAM_ORDER = ("townsfolk", "outsider", "minion", "demon")
# Deutsche Teamnamen laut Glossar des offiziellen Übersetzungsportals
# (https://translation.botc.app/projects/botc-app/glossary/de/): Bürger, Außenseiter, Scherge, Dämon, Reisender.
TEAM_LABEL = {
    "townsfolk": {"de": "Bürger", "en": "Townsfolk"},
    "outsider": {"de": "Außenseiter", "en": "Outsiders"},
    "minion": {"de": "Schergen", "en": "Minions"},
    "demon": {"de": "Dämon", "en": "Demon"},
    "traveller": {"de": "Reisende", "en": "Travellers"},
}
DIFF_LABEL = {"einsteiger": "Einsteiger", "fortgeschritten": "Fortgeschritten", "experte": "Experte"}
STATUS_LABEL = {"entwurf": "Entwurf", "geprueft": "geprüft", "freigegeben": "freigegeben"}

CSS = """
:root{
  --bg:#0f0d0c;--bg2:#17130f;--card:#1d1814;--card2:#251f1a;--line:#3a3029;--ink:#f1e8dc;--mute:#a8998a;
  --gold:#d4b25a;--gold2:#8c7035;--good:#5b9bff;--out:#5fc9bd;--min:#f0875f;--dem:#e0485a;--trav:#b48cf0;
  --parch:#efe2c6;--parch2:#cdb88f;--serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;
  --sans:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:5.5rem}
body{overflow-x:hidden}
body{margin:0;font:16px/1.55 var(--sans);color:var(--ink);background:
  radial-gradient(1200px 500px at 50% -150px,#3b1c1c55,transparent),
  radial-gradient(900px 600px at 100% 0,#1c2a3b33,transparent),var(--bg);min-height:100vh}
a{color:var(--gold)}a:hover{color:#f0d68a}
code{background:#0006;padding:.05rem .35rem;border-radius:4px}
.wrap{max-width:1180px;margin:auto;padding:0 1.25rem}
/* Kopf */
.hero{padding-top:2.6rem;padding-bottom:1.4rem;text-align:center}
.hero .kicker{letter-spacing:.3em;text-transform:uppercase;font-size:.72rem;color:var(--gold)}
.hero h1{font-family:var(--serif);font-weight:600;font-size:clamp(2rem,5vw,3.2rem);margin:.3rem 0 .4rem;
  text-shadow:0 2px 20px #000a}
.hero p{color:var(--mute);max-width:46rem;margin:.2rem auto}
.ornament{display:flex;align-items:center;gap:.8rem;justify-content:center;color:var(--gold2);margin:1rem auto 0;max-width:22rem}
.ornament:before,.ornament:after{content:"";flex:1;height:1px;background:linear-gradient(90deg,transparent,var(--gold2),transparent)}
/* Leiste */
.bar{position:sticky;top:0;z-index:10;background:#0f0d0ce6;backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.bar .wrap{display:flex;flex-wrap:wrap;align-items:center;gap:.6rem 1rem;padding-top:.6rem;padding-bottom:.6rem}
.bar .home{font-family:var(--serif);text-decoration:none;font-size:1.05rem;white-space:nowrap}
.counts{display:flex;flex-wrap:wrap;gap:.3rem;flex:1;scrollbar-width:thin;scrollbar-color:var(--line) transparent}
.counts a{min-width:2.1rem;text-align:center;padding:.15rem .45rem;border:1px solid var(--line);border-radius:999px;
  text-decoration:none;color:var(--ink);font-size:.85rem;font-variant-numeric:tabular-nums}
.counts a:hover{border-color:var(--gold);color:var(--gold)}
.seg{display:inline-flex;border:1px solid var(--line);border-radius:999px;overflow:hidden}
.seg button{background:none;border:0;color:var(--mute);font:inherit;font-size:.8rem;padding:.2rem .7rem;cursor:pointer}
.seg button[aria-pressed=true]{background:var(--gold);color:#1a1408;font-weight:600}
.controls{display:flex;gap:.5rem;flex-wrap:wrap}
/* Abschnitte */
section.count{margin-top:2.2rem}
section.count>h2{font-family:var(--serif);font-weight:600;font-size:1.7rem;margin:0 0 1rem;display:flex;align-items:baseline;gap:.6rem}
section.count>h2 .dist{font-family:var(--sans);font-size:.8rem;color:var(--mute);font-weight:400}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(340px,100%),1fr));gap:1.1rem}
/* Karte */
.card{background:linear-gradient(180deg,var(--card2),var(--card));border:1px solid var(--line);border-radius:16px;
  padding:1.1rem 1.1rem 1rem;box-shadow:0 10px 30px #0006;display:flex;flex-direction:column}
.card.hidden{display:none}
.card header{display:flex;gap:.4rem;align-items:center;flex-wrap:wrap}
.card h3{font-family:var(--serif);font-weight:600;font-size:1.3rem;margin:.45rem 0 .2rem}
.badge{font-size:.72rem;padding:.08rem .55rem;border-radius:999px;border:1px solid currentColor;letter-spacing:.02em}
.einsteiger{color:#8fd18f}.fortgeschritten{color:#e6c35c}.experte{color:#f08c6c}
.st{font-size:.72rem;color:var(--mute)}.st.freigegeben{color:#8fd18f}.st.geprueft{color:var(--gold)}
.meters{display:grid;grid-template-columns:auto 1fr;gap:.25rem .7rem;align-items:center;margin:.5rem 0 .2rem;font-size:.78rem;color:var(--mute)}
.meter{display:block;position:relative;height:6px;border-radius:999px;background:#ffffff14;overflow:visible}
.meter.bal{background:linear-gradient(90deg,var(--dem),#ffffff22 50%,var(--good))}
.meter .pin{position:absolute;top:50%;width:12px;height:12px;border-radius:50%;background:var(--ink);border:2px solid var(--bg);transform:translate(-50%,-50%)}
.meter .fill{height:100%;border-radius:999px;background:linear-gradient(90deg,var(--gold2),var(--gold))}
.teams{display:flex;flex-wrap:wrap;gap:.2rem 1.1rem;margin-top:.2rem}
.team{margin-top:.7rem}
.teams .team .tokens{display:flex;flex-wrap:wrap;gap:.5rem .35rem}
.teams .tok{width:78px}
.none{font-size:.8rem;color:var(--mute);margin:.1rem 0 0}
.team h4{margin:0 0 .35rem;font-size:.7rem;letter-spacing:.14em;text-transform:uppercase;font-weight:600}
.tokens{display:grid;grid-template-columns:repeat(auto-fill,minmax(74px,1fr));gap:.5rem .35rem}
.tok{display:flex;flex-direction:column;align-items:center;text-align:center;text-decoration:none;color:var(--ink);position:relative}
.disc{position:relative;width:62px;height:62px;border-radius:50%;
  background:radial-gradient(circle at 35% 30%,var(--parch),var(--parch2) 75%,#a88f63);
  box-shadow:0 0 0 2px var(--tc,#555),0 4px 10px #0008,inset 0 0 8px #0004;display:grid;place-items:center;transition:transform .15s}
.tok:hover .disc{transform:translateY(-2px) scale(1.04)}
.disc img{width:118%;height:118%;object-fit:contain;position:absolute;inset:-9%;filter:drop-shadow(0 1px 1px #0006)}
.disc .ini{font-family:var(--serif);font-weight:700;color:#3a2a17;font-size:1.15rem}
/* Initialen nur als Rückfall: solange ein Bild im Plättchen steckt, ausblenden (das Skript entfernt Bilder, die nicht laden) */
.disc:has(img) .ini{visibility:hidden}
.tok .nm{font-size:.74rem;line-height:1.2;margin-top:.3rem;max-width:84px}
.tok .sub{font-size:.66rem;color:var(--mute);line-height:1.15}
.tok .as{position:absolute;right:2px;top:38px;width:28px;height:28px}
.tok .as .disc{width:28px;height:28px;box-shadow:0 0 0 1.5px var(--gold),0 2px 5px #000a}
.tok .as .ini{font-size:.6rem}
.tok.small .disc{width:46px;height:46px}.tok.small .ini{font-size:.85rem}
.t-townsfolk{--tc:var(--good);color:var(--good)}.t-outsider{--tc:var(--out);color:var(--out)}
.t-minion{--tc:var(--min);color:var(--min)}.t-demon{--tc:var(--dem);color:var(--dem)}.t-traveller{--tc:var(--trav);color:var(--trav)}
.tok.t-townsfolk,.tok.t-outsider,.tok.t-minion,.tok.t-demon,.tok.t-traveller{color:var(--ink)}
.tip{position:absolute;bottom:calc(100% + 6px);left:50%;transform:translateX(-50%);width:220px;background:#000e;color:var(--ink);
  border:1px solid var(--line);border-radius:8px;padding:.45rem .55rem;font-size:.74rem;line-height:1.35;text-align:left;
  opacity:0;pointer-events:none;transition:opacity .15s;z-index:5}
.tok:hover .tip,.tok:focus-visible .tip{opacity:1}
.bluffs{margin-top:.9rem;padding:.6rem .7rem;border-radius:12px;background:#0004;border:1px dashed var(--line)}
.bluffs h4{color:var(--gold)}
details{margin-top:.55rem;border-top:1px solid var(--line);padding-top:.45rem}
summary{cursor:pointer;color:var(--gold);font-size:.88rem;list-style:none;display:flex;align-items:center;gap:.4rem}
summary::-webkit-details-marker{display:none}
summary:before{content:"›";display:inline-block;transition:transform .15s;font-size:1.1rem;line-height:1}
details[open]>summary:before{transform:rotate(90deg)}
details p,details li{font-size:.88rem;color:#e2d8cb}details b{display:block;margin-top:.5rem;font-size:.8rem;color:var(--mute);text-transform:uppercase;letter-spacing:.08em}
details ul{padding-left:1.1rem;margin:.2rem 0}
.spacer{flex:1}
/* Übersicht */
.scripts{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:1.2rem;margin-top:1.5rem}
.script{display:block;text-decoration:none;color:var(--ink);background:linear-gradient(160deg,var(--card2),var(--card));
  border:1px solid var(--line);border-radius:18px;padding:1.3rem;box-shadow:0 12px 30px #0007;transition:border-color .15s,transform .15s}
.script:hover{border-color:var(--gold);transform:translateY(-2px)}
.script h2{font-family:var(--serif);margin:.2rem 0;font-weight:600}
.script .row{display:flex;gap:.4rem;margin:.9rem 0 .4rem}
.script .row .disc{width:48px;height:48px}
.script .meta{color:var(--mute);font-size:.88rem}
footer{color:var(--mute);font-size:.78rem;text-align:center;padding:3rem 1rem 2rem;max-width:46rem;margin:auto}
/* Sprache */
html[data-lang=de] [lang=en].rn,html[data-lang=en] [lang=de].rn{display:none}
@media (max-width:640px){.bar{position:static}.bar .home{flex:1}.lang{order:1}.controls{order:2;flex-basis:100%}.controls .seg{width:100%}.controls .seg button{flex:1}.counts{flex-wrap:nowrap;overflow-x:auto;flex-basis:100%;order:3;padding-bottom:.2rem}.seg button{padding:.2rem .5rem;font-size:.75rem}.card{padding:.9rem .8rem}.teams .tok{width:70px}.disc{width:54px;height:54px}.tok .as{top:30px}}
@media (hover:none){.tip{display:none}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
"""

JS = """
(function(){
  var root=document.documentElement,KEY='botc-lang';
  function setLang(l){root.dataset.lang=l;try{localStorage.setItem(KEY,l)}catch(e){}
    document.querySelectorAll('[data-setlang]').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.setlang===l)});}
  var saved=null;try{saved=localStorage.getItem(KEY)}catch(e){}
  setLang(saved||root.dataset.lang);
  document.addEventListener('click',function(ev){
    var b=ev.target.closest('[data-setlang]');if(b){setLang(b.dataset.setlang);return;}
    var f=ev.target.closest('[data-filter]');if(!f)return;
    var d=f.dataset.filter;
    document.querySelectorAll('[data-filter]').forEach(function(x){x.setAttribute('aria-pressed',x===f)});
    document.querySelectorAll('.card[data-diff]').forEach(function(c){c.classList.toggle('hidden',d!=='alle'&&c.dataset.diff!==d)});
  });
  document.querySelectorAll('.disc img').forEach(function(img){
    function fail(){img.remove()}
    img.addEventListener('error',fail);if(img.complete&&img.naturalWidth===0)fail();
  });
})();
"""


def e(x) -> str:
    return html.escape(str(x), quote=True)


@lru_cache(maxsize=None)
def translations(lang: str) -> dict:
    f = DATA / "i18n" / f"{lang}.yaml"
    if not f.exists():
        return {}
    return {k: v["name"] for k, v in (yaml.safe_load(f.read_text(encoding="utf-8")) or {}).get("roles", {}).items()}


@lru_cache(maxsize=None)
def icons() -> dict:
    f = DATA / "icons.yaml"
    if not f.exists():
        return {}
    return (yaml.safe_load(f.read_text(encoding="utf-8")) or {}).get("icons", {})


def role_names(script, rid: str) -> dict:
    en = script.role(rid).name if rid in script.roles else rid
    return {"en": en, "de": translations("de").get(rid, en)}


def rn(names: dict) -> str:
    """Rollenname in beiden Sprachen; CSS blendet die nicht gewählte aus."""
    return "".join(f"<span class='rn' lang='{lang}'>{e(names[lang])}</span>" for lang in LANGS)


@lru_cache(maxsize=None)
def _name_pattern():
    """Alle englischen Rollennamen aller Skripte → Muster für Freitexte (längste zuerst)."""
    by_name = {}
    for sid in script_ids():
        for r in load_script(sid).roles.values():
            by_name[r.name] = r.id
    alts = []
    for name in sorted(by_name, key=len, reverse=True):
        # Mehrteilige Namen auch mit Bindestrich ("Drunk-Fortune-Tellers")
        alts.append(r"[ -]".join(re.escape(part) for part in name.split(" ")))
    return re.compile(r"\b(" + "|".join(alts) + r")(s?)\b"), {n.replace(" ", "-"): i for n, i in by_name.items()} | by_name


def localize(text) -> str:
    """Freitext HTML-escapen und englische Rollennamen zweisprachig auszeichnen.

    Nur Rollennamen (Eigennamen) werden ersetzt; Teambegriffe wie "Minion" bleiben stehen,
    weil eine mechanische Übersetzung im Satz falsche Artikel/Fälle erzeugen würde.
    Ein angehängtes Genitiv-/Plural-s bleibt erhalten, außer bei deutschen Namen auf -in.
    """
    pattern, ids = _name_pattern()
    text = str(text or "")
    out, pos = [], 0
    for m in pattern.finditer(text):
        rid = ids.get(m.group(1)) or ids.get(m.group(1).replace("-", " "))
        if not rid:
            continue
        en = m.group(1) + m.group(2)
        de = translations("de").get(rid, m.group(1))
        if m.group(2) and not de.endswith(("in", "s")):
            de += m.group(2)
        out.append(e(text[pos:m.start()]))
        out.append(rn({"de": de, "en": en}))
        pos = m.end()
    out.append(e(text[pos:]))
    return "".join(out)


def both(labels: dict) -> str:
    return rn(labels)


def initials(name: str) -> str:
    parts = [p for p in name.replace("'", "").replace("-", " ").split() if p]
    return (parts[0][0] + (parts[1][0] if len(parts) > 1 else parts[0][1:2])).upper() if parts else "?"


def disc(script, rid: str) -> str:
    names = role_names(script, rid)
    url = icons().get(rid)
    img = (f"<img src='{e(url)}' alt='' loading='lazy' decoding='async' referrerpolicy='no-referrer'>" if url else "")
    return f"<span class='disc'><span class='ini' aria-hidden='true'>{e(initials(names['en']))}</span>{img}</span>"


def token(script, rid: str, *, small: bool = False, believes: str | None = None, sub: str = "") -> str:
    r = script.roles.get(rid)
    team = r.team if r else "traveller"
    names = role_names(script, rid)
    wiki = r.wiki if r else "https://wiki.bloodontheclocktower.com/" + rid
    tip = localize(r.summary) if r else ""
    extra = ""
    if believes:
        bn = role_names(script, believes)
        extra = f"<span class='as' title='glaubt: {e(bn['en'])}'>{disc(script, believes)}</span>"
        sub = "glaubt " + rn(bn)
        tip += f"<br><br><b>Glaubt, {rn(bn)} zu sein.</b>"
    subhtml = f"<span class='sub'>{sub}</span>" if sub else ""
    tiphtml = f"<span class='tip' role='tooltip'>{tip}</span>" if tip else ""
    cls = "tok small" if small else "tok"
    return (f"<a class='{cls} t-{team}' href='{e(wiki)}' target='_blank' rel='noopener'>"
            f"{disc(script, rid)}{extra}<span class='nm'>{rn(names)}</span>{subhtml}{tiphtml}</a>")


def meters(m: dict) -> str:
    z = max(-3.0, min(3.0, m["balance_z"]))
    pos = (z + 3) / 6 * 100
    return (f"<div class='meters'><span title='Balance-Index (z-Wert gegenüber zufälligen legalen Setups)'>Balance</span>"
            f"<span><span class='meter bal'><span class='pin' style='left:{pos:.1f}%'></span></span></span>"
            f"<span></span><span>{m['balance_z']:+.2f} · {e(lean_label(m['balance_z']))}</span>"
            f"<span title='Perzentil der Komplexität gegenüber zufälligen legalen Setups'>Komplexität</span>"
            f"<span><span class='meter'><span class='fill' style='width:{m['complexity_pct']}%;display:block'></span></span></span>"
            f"<span></span><span>Perzentil {m['complexity_pct']}</span></div>")


def ul(items) -> str:
    return "<ul>" + "".join(f"<li>{localize(i)}</li>" for i in items or []) + "</ul>"


def card(script, s) -> str:
    m = metrics(script, s)
    groups = {"townsfolk": s.townsfolk, "outsider": s.outsiders, "minion": s.minions, "demon": [s.demon] if s.demon else []}
    teams = []
    for team in TEAM_ORDER:
        ids = groups[team]
        if not ids:
            continue
        toks = []
        for rid in ids:
            believes = s.drunk_as if rid == "drunk" else s.lunatic_as if rid == "lunatic" else None
            toks.append(token(script, rid, believes=believes))
        teams.append(f"<div class='team'><h4 class='t-{team}'>{both(TEAM_LABEL[team])} · {len(ids)}</h4>"
                     f"<div class='tokens'>{''.join(toks)}</div></div>")
    rec = s.bluffs.get("recommended") or []
    bl = (f"<div class='tokens'>{''.join(token(script, b, small=True) for b in rec)}</div>" if rec
          else "<p class='none'>Keine Bluffs – unter 7 Spielern offiziell nicht vorgesehen (siehe Bluff-Hinweise).</p>")
    notes = s.storyteller_notes
    trav = ""
    t = s.travellers or {}
    if t.get("count"):
        pool = "".join(token(script, x, small=True) for x in t.get("pool", []))
        trav = (f"<details><summary>{both(TEAM_LABEL['traveller'])} ({t['count']}, höchstens {t.get('evil_max', 0)} böse)</summary>"
                f"<div class='tokens' style='margin-top:.5rem'>{pool}</div><p>{localize(t.get('notes', ''))}</p></details>")
    diff = s.difficulty
    return (f"<article class='card' id='{e(s.id)}' data-diff='{e(diff)}'>"
            f"<header><span class='badge {e(diff)}'>{e(DIFF_LABEL.get(diff, diff))}</span>"
            f"<span class='st {e(s.status)}'>{e(STATUS_LABEL.get(s.status, s.status))}</span></header>"
            f"<h3>{localize(s.title)}</h3>{meters(m)}<div class='teams'>{''.join(teams)}</div>"
            f"<div class='bluffs'><div class='team' style='margin:0'><h4>Demon-Bluffs</h4>{bl}</div></div>"
            f"<span class='spacer'></span>"
            f"<details><summary>Begründung</summary><p>{localize(s.rationale)}</p></details>"
            f"<details><summary>Bluff-Hinweise</summary><p>{localize(s.bluffs.get('notes', ''))}</p></details>"
            f"<details><summary>Storyteller-Notizen</summary><b>Erste Nacht</b>{ul(notes.get('first_night'))}"
            f"<b>Aufpassen</b>{ul(notes.get('watch_out'))}<b>Tipps</b>{ul(notes.get('tips'))}</details>{trav}</article>")


def lang_switch() -> str:
    return ("<div class='seg' role='group' aria-label='Sprache der Rollennamen'>"
            + "".join(f"<button type='button' data-setlang='{l}' aria-pressed='{str(l == DEFAULT_LANG).lower()}'>{l.upper()}</button>"
                      for l in LANGS) + "</div>")


def diff_filter() -> str:
    opts = [("alle", "Alle"), *DIFF_LABEL.items()]
    return ("<div class='seg' role='group' aria-label='Schwierigkeit filtern'>"
            + "".join(f"<button type='button' data-filter='{k}' aria-pressed='{str(k == 'alle').lower()}'>{e(v)}</button>"
                      for k, v in opts) + "</div>")


def page(title: str, body: str) -> str:
    return (f"<!DOCTYPE html><html lang='de' data-lang='{DEFAULT_LANG}'><head><meta charset='utf-8'>"
            "<meta name='viewport' content='width=device-width,initial-scale=1'><meta name='color-scheme' content='dark'>"
            f"<title>{e(title)}</title><style>{CSS}</style></head><body>{body}"
            "<footer>Inoffizielles Community-Projekt, nicht mit The Pandemonium Institute verbunden. "
            "Blood on the Clocktower, Rollennamen und Token-Grafiken © The Pandemonium Institute; die Grafiken werden aus dem "
            "<a href='https://wiki.bloodontheclocktower.com'>offiziellen Wiki</a> eingebunden, die deutschen Namen stammen aus dem "
            "<a href='https://translation.botc.app/projects/botc-app/game-content/de/'>offiziellen Übersetzungsportal</a>. "
            "Rollentexte bitte im Almanach bzw. Wiki nachlesen.</footer>"
            f"<script>{JS}</script></body></html>")


def sorted_script_ids() -> list[str]:
    """Skripte nach Schwierigkeit (level), bei Gleichstand nach Reihenfolge in config/generation.yaml."""
    configured = list(load_config().get("scripts", []))
    levels = list(DIFF_LABEL)

    def key(sid: str):
        level = load_script(sid).level
        return (levels.index(level) if level in levels else len(levels),
                configured.index(sid) if sid in configured else len(configured), sid)

    return sorted(script_ids(), key=key)


def build(out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    tiles = []
    for sid in sorted_script_ids():
        folder = SETUPS / sid
        files = sorted(folder.glob("*-spieler.yaml")) if folder.exists() else []
        if not files:
            continue
        script = load_script(sid)
        nav, sections, variants, players = [], [], 0, []
        for f in files:
            doc, setups = load_file(f)
            n = doc["players"]
            players.append(n)
            variants += len(setups)
            nav.append(f"<a href='#p{n}'>{n}</a>")
            sections.append(f"<section class='count' id='p{n}'><h2>{n} Spieler</h2><div class='grid'>"
                            + "".join(card(script, s) for s in setups) + "</div></section>")
        bar = (f"<div class='bar'><div class='wrap'><a class='home' href='index.html'>← Übersicht</a>"
               f"<nav class='counts' aria-label='Spielerzahl'>{''.join(nav)}</nav>"
               f"<div class='controls'>{diff_filter()}</div><div class='lang'>{lang_switch()}</div></div></div>")
        hero = (f"<div class='wrap hero'><div class='kicker'>Setups</div><h1>{e(script.name)}</h1>"
                f"<p>{len(files)} Spielerzahlen · {variants} Varianten. Fahre über ein Plättchen für eine Kurzbeschreibung; "
                f"ein Klick öffnet die Rolle im offiziellen Wiki.</p><div class='ornament'>✦</div></div>")
        body = f"{bar}{hero}<main class='wrap'>{''.join(sections)}</main>"
        (out / f"{sid}.html").write_text(page(f"{script.name} – Setups", body), encoding="utf-8")
        demons = [r.id for r in script.by_team("demon")][:5]
        row = "".join(f"<span class='t-demon' style='--tc:var(--dem)'>{disc(script, d)}</span>" for d in demons)
        tiles.append(f"<a class='script' href='{sid}.html'><div class='kicker' style='color:var(--gold);font-size:.7rem;"
                     f"letter-spacing:.2em;text-transform:uppercase'>{e(DIFF_LABEL.get(script.level, script.level))}</div><h2>{e(script.name)}</h2>"
                     f"<div class='row'>{row}</div><div class='meta'>{min(players)}–{max(players)} Spieler · {variants} Varianten</div></a>")
    hero = ("<div class='wrap hero'><div class='kicker'>Blood on the Clocktower</div><h1>Setups für jede Runde</h1>"
            "<p>KI-gestützt erzeugte, regelgeprüfte und von Menschen reviewte Rollen-Beutel – mit Bluffs, "
            "Storyteller-Notizen und einer Einschätzung von Balance und Komplexität.</p><div class='ornament'>✦</div></div>")
    body = (f"{hero}<main class='wrap'><div class='scripts'>{''.join(tiles) or '<p>Noch keine Setups.</p>'}</div></main>")
    (out / "index.html").write_text(page("BotC Setups", body), encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")
