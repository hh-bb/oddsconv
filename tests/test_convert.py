import pytest

from oddsconv import american_to_decimal, decimal_to_american, decimal_to_fractional, fractional_to_decimal


@pytest.mark.parametrize("frac,dec", [("5/2", 3.5), ("1/1", 2.0), ("1/4", 1.25), ("100/30", 1 + 10 / 3)])
def test_fractional(frac, dec):
    assert fractional_to_decimal(frac) == pytest.approx(dec)


def test_fractional_roundtrip():
    assert decimal_to_fractional(3.5) == "5/2"
    assert decimal_to_fractional(1.25) == "1/4"


@pytest.mark.parametrize("am,dec", [(150, 2.5), (-200, 1.5), (100, 2.0), (-100, 2.0)])
def test_american(am, dec):
    assert american_to_decimal(am) == pytest.approx(dec)


@pytest.mark.parametrize("dec,am", [(2.5, 150), (1.5, -200), (2.0, 100)])
def test_decimal_to_american(dec, am):
    assert decimal_to_american(dec) == am


def test_american_rejects_between():
    with pytest.raises(ValueError):
        american_to_decimal(50)
