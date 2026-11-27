import numpy as np
import pytest

import oddsconv as o

MARKETS = [
    [2.0, 3.6, 4.0],     # Bournemouth v Villa 2015, B365
    [1.25, 6.0, 13.0],   # big favourite
    [2.9, 3.2, 2.6],     # coin flip
    [1.01, 30.0, 200.0], # silly odds
]


@pytest.mark.parametrize("method", sorted(o.METHODS))
@pytest.mark.parametrize("odds", MARKETS)
@pytest.mark.filterwarnings("ignore:additive")
def test_sums_to_one_and_valid(method, odds):
    p = o.fair(odds, method)
    assert p.sum() == pytest.approx(1)
    assert (p > 0).all() and (p < 1).all()


@pytest.mark.parametrize("method", sorted(o.METHODS))
def test_vectorised_matches_rowwise(method):
    rows = np.array(MARKETS[:3])
    batch = o.fair(rows, method)
    for i, r in enumerate(rows):
        np.testing.assert_allclose(batch[i], o.fair(r, method), atol=1e-9)


@pytest.mark.parametrize("method", sorted(o.METHODS))
def test_order_preserved(method):
    p = o.fair([1.5, 4.0, 7.0], method)
    assert p[0] > p[1] > p[2]


def test_fair_odds_unchanged():
    # no margin, every method should give back 1/odds
    odds = [2.0, 4.0, 4.0]
    for m in o.METHODS:
        np.testing.assert_allclose(o.fair(odds, m), [0.5, 0.25, 0.25], atol=1e-6)


def test_overround():
    assert o.overround([2.0, 3.6, 4.0]) == pytest.approx(0.5 + 1 / 3.6 + 0.25 - 1)


def test_shin_z_positive_with_margin():
    _, z = o.shin([2.0, 3.6, 4.0], return_z=True)
    assert 0 < z < 0.1


def test_power_and_shin_shrink_longshots_more():
    odds = [1.25, 6.0, 13.0]
    mult = o.multiplicative(odds)
    for m in (o.power, o.shin):
        assert m(odds)[2] < mult[2]


def test_unknown_method():
    with pytest.raises(ValueError, match="pick one of"):
        o.fair([2, 2], "magic")


def test_additive_warns_on_lopsided_market():
    with pytest.warns(UserWarning, match="shin"):
        o.additive([1.01, 30.0, 200.0])
