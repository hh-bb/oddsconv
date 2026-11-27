# oddsconv

Odds conversion and bookmaker margin removal, vectorised with numpy.

Bookmaker odds imply probabilities that add up to more than 100%. The excess is the margin. Removing it sounds trivial (divide by the total) but that's only one of several methods, and they disagree most on longshots.

## Install

```
pip install git+https://github.com/hh-bb/oddsconv
```

## Example

```python
import oddsconv as o

odds = [1.25, 6.0, 13.0]       # home, draw, away

o.overround(odds)               # 0.044  -> 4.4% margin
o.fair(odds, "multiplicative")  # [0.767, 0.160, 0.074]
o.fair(odds, "shin")            # [0.781, 0.154, 0.065]
```

Same market, four methods:

| method | home 1.25 | draw 6.0 | away 13.0 |
|---|---|---|---|
| raw 1/odds | 0.800 | 0.167 | 0.077 |
| multiplicative | 0.767 | 0.160 | 0.074 |
| additive | 0.785 | 0.152 | 0.062 |
| power | 0.788 | 0.147 | 0.065 |
| shin | 0.781 | 0.154 | 0.065 |

Multiplicative leaves the away win 14% higher than Shin does. If the market really overprices longshots (it usually does, see [epl-longshot-bias](https://github.com/hh-bb/epl-longshot-bias)), that difference is the whole edge.

## Whole dataframes at once

Every method takes an `(n, k)` array, so a season is one call:

```python
p = o.fair(df[["B365H", "B365D", "B365A"]].to_numpy(), "shin")
```

## Methods

- `multiplicative`: scale all outcomes equally. The common default.
- `additive`: subtract the same amount from each. Breaks on very lopsided markets, warns and clips.
- `power`: `p = q ** k`. Shrinks longshots more.
- `shin`: models a share of insider money. Usually the best calibrated of the four on football 1X2.

## Conversions

```python
o.fractional_to_decimal("5/2")  # 3.5
o.american_to_decimal(-200)     # 1.5
o.decimal_to_american(2.5)      # 150
```

## References

- Shin, H. S. (1993). Measuring the incidence of insider trading in a market for state-contingent claims. *The Economic Journal*.
- Štrumbelj, E. (2014). On determining probability forecasts from betting odds. *International Journal of Forecasting*.
