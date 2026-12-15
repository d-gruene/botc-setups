"""Eichung der Heuristik an offiziellen Empfehlungen (Regressionstests).

Wenn sich Gewichte ändern, müssen diese Anker weiterhin stimmen – sonst ist die Heuristik
nicht mehr mit den Empfehlungen von The Pandemonium Institute vereinbar.
"""
from botc.balance import metrics
from botc.rules import check_lints, profile

from test_rules import BMR, TB, mk

TPI_TB_BEGINNER = [
    # Ben Burns (TPI): Imp, Scarlet Woman, Recluse, ein Starter-Info, Empath, FT, Undertaker, Monk, + 1, ein TF als Drunk
    mk(TB, 9, ["chef", "empath", "fortuneteller", "undertaker", "monk"], ["recluse", "drunk"], ["scarletwoman"], "imp",
       drunk_as="virgin", difficulty="einsteiger"),
    mk(TB, 9, ["washerwoman", "empath", "fortuneteller", "undertaker", "virgin"], ["recluse", "drunk"], ["scarletwoman"], "imp",
       drunk_as="monk", difficulty="einsteiger"),
    mk(TB, 8, ["librarian", "empath", "fortuneteller", "undertaker", "monk"], ["recluse"], ["scarletwoman"], "imp",
       difficulty="einsteiger"),
]


def in_profile(script, s):
    m = metrics(script, s)
    p = profile(s.difficulty)
    return p["balance_z"][0] <= m["balance_z"] <= p["balance_z"][1] and p["complexity_pct"][0] <= m["complexity_pct"] <= p["complexity_pct"][1]


def test_tpi_beginner_bags_fit_beginner_profile():
    for s in TPI_TB_BEGINNER:
        assert in_profile(TB, s), metrics(TB, s)
        assert not [l for l in check_lints(TB, s) if l.level == "warning"]


def test_bmr_almanac_setup_is_low_complexity():
    s = mk(BMR, 8, ["gambler", "gossip", "chambermaid", "grandmother"], ["tinker", "moonchild"], ["godfather"], "zombuul",
           difficulty="einsteiger")
    m = metrics(BMR, s)
    assert m["complexity_pct"] <= profile("einsteiger")["complexity_pct"][1]
    # Bekannt: Die Heuristik stuft dieses einfach zu leitende Setup als böse-lastig ein (BMR gilt insgesamt als
    # leicht böse-lastig). Der Test dokumentiert das, damit Änderungen bewusst passieren.
    assert m["balance_z"] < 0


def test_reference_is_consistent_across_player_counts():
    """Praxistest 2: Der Maßstab darf nicht von der Häufigkeit des Barons abhängen."""
    import random
    import statistics
    from botc.balance import random_setup
    rng = random.Random(7)
    means = {}
    for n in (9, 15):
        vals = []
        for _ in range(1500):
            s = random_setup(TB, n, rng)
            if "baron" not in s.minions:
                vals.append(metrics(TB, s)["balance_z"])
        means[n] = statistics.fmean(vals)
    assert abs(means[9] - means[15]) < 0.3, means
