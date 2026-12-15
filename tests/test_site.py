"""Webseite: Build läuft offline, jede Rolle hat deutschen Namen und Token-Bild-URL."""
import re

import pytest

from botc.assets import all_role_ids
from botc.site import build, icons, translations

ROLE_IDS = all_role_ids()


@pytest.mark.parametrize("rid", ROLE_IDS)
def test_role_has_german_name(rid):
    assert translations("de").get(rid), f"{rid} fehlt in data/i18n/de.yaml – `python -m botc fetch-assets` ausführen"


@pytest.mark.parametrize("rid", ROLE_IDS)
def test_role_has_icon_url(rid):
    url = icons().get(rid, "")
    assert url.startswith("https://wiki.bloodontheclocktower.com/images/"), f"{rid}: {url!r}"


def test_site_builds_with_both_languages(tmp_path):
    build(tmp_path)
    tb = (tmp_path / "trouble-brewing.html").read_text(encoding="utf-8")
    assert "<span class='tr' lang='de'>Waschweib</span><span class='tr' lang='en'>Washerwoman</span>" in tb
    assert "data-setlang='en'" in tb
    # Token-Bilder werden nur verlinkt, nicht ausgeliefert
    assert re.search(r"<img src='https://wiki\.bloodontheclocktower\.com/images/[^']+Icon_imp\.png'", tb)
    assert not list(tmp_path.glob("**/*.png"))
    assert (tmp_path / "index.html").exists()


def test_team_names_follow_official_glossary():
    from botc.site import TEAM_LABEL
    assert TEAM_LABEL["townsfolk"]["de"] == "Bürger"
    assert TEAM_LABEL["minion"]["de"] == "Schergen"


def test_scripts_sorted_by_difficulty(tmp_path):
    from botc.site import sorted_script_ids
    ids = sorted_script_ids()
    assert ids.index("trouble-brewing") < ids.index("bad-moon-rising")
    build(tmp_path)
    index = (tmp_path / "index.html").read_text(encoding="utf-8")
    assert index.index("trouble-brewing.html") < index.index("bad-moon-rising.html")


def test_initials_hidden_behind_loaded_token_image():
    from botc.site import CSS
    assert ".disc:has(img) .ini{visibility:hidden}" in CSS


def test_german_free_text_uses_german_role_names():
    from botc.site import localize
    out = localize("Der Poisoner und der Drunk-Fortune-Tellers; im Pool <b>")
    assert out == "Der Giftmischer und der Trunkenbold-Wahrsagerin; im Pool &lt;b&gt;"  # Pool ≠ Po, escaped
    assert localize("eine Minion") == "eine Minion"  # Teambegriffe bleiben unverändert


def test_site_contains_full_english_version(tmp_path):
    build(tmp_path)
    bmr = (tmp_path / "bad-moon-rising.html").read_text(encoding="utf-8")
    assert "<span class='tr' lang='de'>Aufladen</span><span class='tr' lang='en'>Charging Up</span>" in bmr
    assert "<span class='tr' lang='en'>Rationale</span>" in bmr
    assert "not yet translated" not in bmr  # CI erzwingt vollständige Übersetzungen
