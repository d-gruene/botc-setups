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
    assert "<span class='rn' lang='de'>Waschweib</span><span class='rn' lang='en'>Washerwoman</span>" in tb
    assert "data-setlang='en'" in tb
    # Token-Bilder werden nur verlinkt, nicht ausgeliefert
    assert re.search(r"<img src='https://wiki\.bloodontheclocktower\.com/images/[^']+Icon_imp\.png'", tb)
    assert not list(tmp_path.glob("**/*.png"))
    assert (tmp_path / "index.html").exists()
