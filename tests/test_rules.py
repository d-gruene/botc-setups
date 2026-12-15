"""Praxistests der Regel-Engine mit Referenz-Setups und bewusst fehlerhaften Setups."""
import pytest

from botc.balance import metrics
from botc.data import load_script
from botc.model import Setup
from botc.rules import allowed_outsider_counts, check_lints, check_rules

TB = load_script("trouble-brewing")
BMR = load_script("bad-moon-rising")


def mk(script, players, tf, os_, mi, demon, **kw):
    s = Setup(script=script.id, players=players, id="t", title="t", difficulty=kw.pop("difficulty", "fortgeschritten"),
              townsfolk=tf, outsiders=os_, minions=mi, demon=demon, rationale="r",
              storyteller_notes={"first_night": ["x"], "watch_out": ["x"], "tips": ["x"]},
              travellers=kw.pop("travellers", {"count": max(0, players - 15)}), **kw)
    if "bluffs" not in kw:
        taken = set(s.in_play) | {s.drunk_as}
        good = [r.id for r in script.by_team("townsfolk") if r.id not in taken]
        s.bluffs = {"recommended": good[:3], "notes": "n"}
    return s


def errors(script, s):
    return [i.code for i in check_rules(script, s) if i.level == "error"]


# ---------- Referenz-Setups aus offiziellen/TPI-Empfehlungen ----------

def test_tpi_beginner_tb_nine_players_is_legal():
    # Ben Burns (TPI): Imp, Scarlet Woman, Recluse, Chef, Empath, Fortune Teller, Undertaker, Monk + 1, ein TF ist der Drunk
    s = mk(TB, 9, ["chef", "empath", "fortuneteller", "undertaker", "monk"], ["recluse", "drunk"], ["scarletwoman"], "imp",
           drunk_as="virgin", difficulty="einsteiger")
    assert errors(TB, s) == []
    assert not [l for l in check_lints(TB, s) if l.level == "warning"]


def test_bmr_almanac_first_time_setup_is_legal_and_recognised():
    s = mk(BMR, 8, ["gambler", "gossip", "chambermaid", "grandmother"], ["tinker", "moonchild"], ["godfather"], "zombuul")
    assert errors(BMR, s) == []
    assert "bmr-recommended-first" in [l.code for l in check_lints(BMR, s)]


# ---------- Setup-Modifikatoren ----------

def test_baron_adds_two_outsiders():
    assert allowed_outsider_counts(TB, 7, ["baron", "imp"]) == {2}
    ok = mk(TB, 7, ["chef", "empath", "monk"], ["saint", "recluse"], ["baron"], "imp")
    bad = mk(TB, 7, ["chef", "empath", "monk", "virgin", "soldier"], [], ["baron"], "imp")
    assert errors(TB, ok) == []
    assert "E-COUNTS" in errors(TB, bad)


def test_baron_at_fifteen_uses_all_four_outsiders():
    assert allowed_outsider_counts(TB, 15, ["baron", "poisoner", "spy", "imp"]) == {4}


def test_godfather_with_zero_base_outsiders_must_add():
    assert allowed_outsider_counts(BMR, 10, ["godfather", "assassin", "po"]) == {1}


def test_godfather_with_two_base_outsiders_may_go_either_way():
    assert allowed_outsider_counts(BMR, 9, ["godfather", "po"]) == {1, 3}


def test_no_modifier_means_base_count():
    assert allowed_outsider_counts(TB, 12, ["poisoner", "spy", "imp"]) == {2}


# ---------- Drunk / Lunatic / Bluffs ----------

def test_drunk_needs_fake_townsfolk_not_in_play():
    base = dict(tf=["chef", "empath", "monk", "virgin", "soldier"], os_=["drunk"], mi=["poisoner"], demon="imp")
    assert "E-DRUNK" in errors(TB, mk(TB, 8, **base))
    assert "E-DRUNK" in errors(TB, mk(TB, 8, **base, drunk_as="chef"))
    assert errors(TB, mk(TB, 8, **base, drunk_as="slayer")) == []


def test_lunatic_needs_demon_on_script():
    base = dict(tf=["sailor", "chambermaid", "exorcist", "innkeeper", "gambler"], os_=["lunatic"], mi=["assassin"], demon="po")
    assert "E-LUNATIC" in errors(BMR, mk(BMR, 8, **base))
    assert "E-LUNATIC" in errors(BMR, mk(BMR, 8, **base, lunatic_as="imp"))
    assert errors(BMR, mk(BMR, 8, **base, lunatic_as="shabaloth")) == []


def test_bluffs_must_be_three_good_roles_out_of_play():
    tf = ["chef", "empath", "monk", "virgin", "soldier"]
    assert "E-BLUFFS" in errors(TB, mk(TB, 8, tf, ["saint"], ["spy"], "imp", bluffs={"recommended": ["chef", "mayor", "slayer"], "notes": "n"}))
    assert "E-BLUFFS" in errors(TB, mk(TB, 8, tf, ["saint"], ["spy"], "imp", bluffs={"recommended": ["poisoner", "mayor", "slayer"], "notes": "n"}))
    assert "E-BLUFFS" in errors(TB, mk(TB, 8, tf, ["saint"], ["spy"], "imp", bluffs={"recommended": ["mayor", "slayer"], "notes": "n"}))
    assert "E-BLUFFS" in errors(TB, mk(TB, 8, tf, ["saint"], ["spy"], "imp", bluffs={"recommended": ["drunk", "mayor", "slayer"], "notes": "n"}))
    assert errors(TB, mk(TB, 8, tf, ["saint"], ["spy"], "imp", bluffs={"recommended": ["butler", "mayor", "slayer"], "notes": "n"})) == []


# ---------- Struktur ----------

def test_duplicates_wrong_script_and_wrong_team_fail():
    assert "E-DUPLICATE" in errors(TB, mk(TB, 7, ["chef", "chef", "empath", "monk", "virgin"], [], ["spy"], "imp"))
    assert "E-UNKNOWN" in errors(TB, mk(TB, 7, ["chef", "sailor", "empath", "monk", "virgin"], [], ["spy"], "imp"))
    assert "E-TEAM" in errors(TB, mk(TB, 7, ["chef", "saint", "empath", "monk", "virgin"], [], ["spy"], "imp"))


@pytest.mark.parametrize("players,travellers", [(15, 0), (16, 1), (18, 3), (20, 5)])
def test_traveller_counts(players, travellers):
    tf = ["washerwoman", "librarian", "investigator", "chef", "empath", "fortuneteller", "undertaker", "monk", "ravenkeeper"]
    t = {"count": travellers, "pool": ["scapegoat", "gunslinger", "beggar", "bureaucrat", "thief"][: max(travellers, 0)], "evil_max": 1}
    s = mk(TB, players, tf, ["saint", "recluse"], ["poisoner", "spy", "scarletwoman"], "imp",
           bluffs={"recommended": ["virgin", "slayer", "soldier"], "notes": "n"}, travellers=t)
    assert errors(TB, s) == []
    s.travellers = {"count": travellers + 1, "pool": t["pool"]}
    assert "E-TRAVELLERS" in errors(TB, s)


# ---------- Lints ----------

def test_beginner_lints_fire():
    s = mk(TB, 8, ["chef", "empath", "monk", "virgin", "slayer"], ["saint"], ["spy"], "imp", difficulty="einsteiger")
    assert "tb-early-end-beginner" in [l.code for l in check_lints(TB, s)]


def test_bmr_small_shabaloth_warns():
    s = mk(BMR, 7, ["sailor", "chambermaid", "exorcist", "innkeeper", "gambler"], [], ["assassin"], "shabaloth")
    codes = [l.code for l in check_lints(BMR, s)]
    assert "bmr-shabaloth-small" in codes


# ---------- Heuristik-Plausibilität ----------

def test_heuristic_orders_obvious_cases():
    soft = mk(TB, 9, ["chef", "empath", "fortuneteller", "undertaker", "monk"], ["butler", "recluse"], ["scarletwoman"], "imp")
    hard = mk(TB, 9, ["chef", "soldier", "mayor", "virgin", "monk"], ["saint", "drunk"], ["poisoner"], "imp", drunk_as="empath")
    assert metrics(TB, soft)["balance_z"] > metrics(TB, hard)["balance_z"]


def test_shabaloth_is_more_evil_than_zombuul():
    tf = ["sailor", "chambermaid", "exorcist", "innkeeper", "gambler"]
    a = mk(BMR, 7, tf, [], ["assassin"], "zombuul")
    b = mk(BMR, 7, tf, [], ["assassin"], "shabaloth")
    assert metrics(BMR, a)["balance_z"] > metrics(BMR, b)["balance_z"]


def test_bmr_is_more_complex_than_tb_on_average():
    a = mk(TB, 8, ["chef", "empath", "monk", "virgin", "soldier"], ["saint"], ["spy"], "imp")
    b = mk(BMR, 8, ["sailor", "chambermaid", "exorcist", "innkeeper", "gambler"], ["lunatic"], ["godfather"], "pukka", lunatic_as="po")
    # Godfather erzwingt hier +/-1 Outsider – nur die Komplexität wird verglichen
    assert metrics(BMR, b)["complexity_raw"] > metrics(TB, a)["complexity_raw"]


# ---------- Nacht 1 (aus Praxistest 1: falsche Reihenfolge Chef/Empath) ----------
from botc.rules import check_first_night, night1_skeleton  # noqa: E402


def test_night1_order_is_enforced():
    s = mk(TB, 9, ["chef", "fortuneteller", "slayer", "mayor", "soldier"], ["saint", "drunk"], ["poisoner"], "imp", drunk_as="empath")
    s.storyteller_notes["first_night"] = ["Minion-Info - x", "Dämon-Info - x", "Poisoner - x", "Drunk - glaubt Empath", "Chef - x", "Fortune Teller - x"]
    assert "E-NIGHT1-ORDER" in [i.code for i in check_first_night(TB, s)]
    s.storyteller_notes["first_night"] = ["Minion-Info - x", "Dämon-Info - x", "Poisoner - x", "Chef - x", "Drunk - glaubt Empath", "Fortune Teller - x"]
    assert check_first_night(TB, s) == []


def test_night1_rejects_roles_that_do_not_wake():
    s = mk(TB, 9, ["chef", "empath", "fortuneteller", "undertaker", "monk"], ["recluse", "saint"], ["poisoner"], "imp")
    s.storyteller_notes["first_night"] = ["Minion-Info - x", "Dämon-Info - x", "Undertaker - x"]
    assert "E-NIGHT1-ROLE" in [i.code for i in check_first_night(TB, s)]


def test_night1_skeleton_puts_lunatic_between_minion_and_demon_info():
    s = mk(BMR, 8, ["sailor", "chambermaid", "exorcist", "innkeeper", "gambler"], ["lunatic"], ["assassin"], "po", lunatic_as="po")
    sk = night1_skeleton(BMR, s)
    names = [x.split(" - ")[0] for x in sk]
    assert names.index("Minion-Info") < names.index("Lunatic") < names.index("Dämon-Info") < names.index("Sailor")


def test_spy_with_saint_needs_acknowledgement():
    s = mk(TB, 9, ["librarian", "investigator", "chef", "ravenkeeper", "virgin"], ["recluse", "saint"], ["spy"], "imp")
    codes = {l.code: l.level for l in check_lints(TB, s)}
    assert codes.get("tb-spy-saint") == "warning"
    assert codes.get("tb-no-repeating-info") == "warning"


def test_drunk_strength_depends_on_fake_role():
    base = dict(tf=["washerwoman", "fortuneteller", "undertaker", "monk", "virgin"], os_=["drunk", "recluse"], mi=["poisoner"], demon="imp")
    weak = mk(TB, 9, **base, drunk_as="chef")
    strong = mk(TB, 9, **base, drunk_as="empath")
    assert metrics(TB, strong)["balance_z"] < metrics(TB, weak)["balance_z"]


def test_no_bluffs_and_no_evil_info_below_seven():
    s = mk(TB, 6, ["washerwoman", "empath", "monk"], ["butler"], ["scarletwoman"], "imp", bluffs={"recommended": [], "notes": "n"})
    assert errors(TB, s) == []
    s.bluffs = {"recommended": ["chef", "librarian", "investigator"], "notes": "n"}
    assert "E-BLUFFS" in errors(TB, s)
    s.storyteller_notes["first_night"] = ["Minion-Info - x", "Washerwoman - x"]
    assert "E-NIGHT1-INFO" in [i.code for i in check_first_night(TB, s)]


def test_night1_requires_all_waking_roles():
    s = mk(TB, 8, ["librarian", "empath", "undertaker", "soldier", "mayor"], ["drunk"], ["spy"], "imp", drunk_as="investigator")
    s.storyteller_notes["first_night"] = ["Minion-Info - x", "Dämon-Info - x", "Librarian - x", "Empath - x", "Spy - x"]
    assert "E-NIGHT1-MISSING" in [i.code for i in check_first_night(TB, s)]
    s.storyteller_notes["first_night"] = night1_skeleton(TB, s)
    assert check_first_night(TB, s) == []


def test_formatter_writes_no_aliases():
    from botc import io as sio
    shared = ["scapegoat", "beggar"]
    out = sio.dump({"a": {"pool": shared}, "b": {"pool": shared}})
    assert "&id" not in out and "*id" not in out


def test_lunatic_as_pukka_chooses_on_night_one():
    s = mk(BMR, 9, ["minstrel", "courtier", "gossip", "fool", "innkeeper"], ["goon", "lunatic"], ["devilsadvocate"], "shabaloth", lunatic_as="pukka")
    lines = night1_skeleton(BMR, s)
    assert any(l.startswith("Lunatic") and "Schein-Pukka" in l for l in lines)
    assert any(l.startswith("Dämon-Info") and "vom Lunatic gewählten" in l for l in lines)
    s.lunatic_as = "po"
    lines = night1_skeleton(BMR, s)
    assert not any("Schein-" in l for l in lines)
