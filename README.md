# 📐 oddsconv · Odds Conversion & Margin Removal

[🇬🇧 Read in English](#en) | [🇦🇷 Leer en Español](#es)

[![Python](https://img.shields.io/badge/Python-3-3776AB?style=flat&logo=python&logoColor=white)]([https://www.python.org/](https://www.python.org/))
[![NumPy](https://img.shields.io/badge/NumPy-Vectorised-013243?style=flat&logo=numpy&logoColor=white)](https://numpy.org/)
[![Used by](https://img.shields.io/badge/Used_by-epl--longshot--bias-4B5563?style=flat)](https://github.com/hh-bb/epl-longshot-bias)

---

<a id="en"></a>
## 🇬🇧 English Version

### 📌 Overview
Odds conversion and bookmaker margin removal, vectorised with numpy. Bookmaker odds imply probabilities that add up to more than 100%. The excess is the margin. Removing it sounds trivial (divide by the total) but that's only one of several methods, and they disagree most on longshots.

### 🏆 Example Comparison
`odds = [1.25, 6.0, 13.0]` (home, draw, away), `o.overround(odds)` -> `0.044` (4.4% margin):

| method | home 1.25 | draw 6.0 | away 13.0 |
|---|---|---|---|
| raw 1/odds | 0.800 | 0.167 | 0.077 |
| multiplicative | 0.767 | 0.160 | 0.074 |
| additive | 0.785 | 0.152 | 0.062 |
| power | 0.788 | 0.147 | 0.065 |
| shin | 0.781 | 0.154 | 0.065 |

Multiplicative leaves the away win 14% higher than Shin does. If the market really overprices longshots (it usually does, see [epl-longshot-bias](https://github.com/hh-bb/epl-longshot-bias)), that difference is the whole edge.

### 🧭 Methods & Conversions
- `multiplicative`: scale all outcomes equally. The common default.
- `additive`: subtract the same amount from each. Breaks on very lopsided markets, warns and clips.
- `power`: `p = q ** k`. Shrinks longshots more.
- `shin`: models a share of insider money. Usually the best calibrated of the four on football 1X2.
- Every method takes an `(n, k)` array, so a season is one call: `p = o.fair(df[["B365H", "B365D", "B365A"]].to_numpy(), "shin")`.
- Conversions: `o.fractional_to_decimal("5/2")` (`3.5`), `o.american_to_decimal(-200)` (`1.5`), `o.decimal_to_american(2.5)` (`150`).

### 📁 Project Structure
- `oddsconv` package (imported as `import oddsconv as o`)

### ▶️ How to Run
`pip install git+[https://github.com/hh-bb/oddsconv](https://github.com/hh-bb/oddsconv)`

`import oddsconv as o`
`odds = [1.25, 6.0, 13.0]`
`o.overround(odds)`
`o.fair(odds, "multiplicative")`
`o.fair(odds, "shin")`
`o.fractional_to_decimal("5/2")`
`o.american_to_decimal(-200)`
`o.decimal_to_american(2.5)`

### ⚠️ Caveats & References
- `additive` breaks on very lopsided markets, warns and clips.
- Shin, H. S. (1993). Measuring the incidence of insider trading in a market for state-contingent claims. The Economic Journal.
- Štrumbelj, E. (2014). On determining probability forecasts from betting odds. International Journal of Forecasting.

---

<a id="es"></a>
## 🇦🇷 Versión en Español

### 📌 Descripción General
Conversión de cuotas y remoción de margen de casas de apuestas, vectorizada con `numpy`. Las cuotas de una casa implican probabilidades que suman más del 100%. El exceso es el margen. Quitarlo parece trivial (dividir por el total), pero es solo uno de varios métodos, y donde más difieren es en las cuotas largas (*longshots*).

### 🏆 Comparación de Ejemplo
`odds = [1.25, 6.0, 13.0]` (local, empate, visitante), `o.overround(odds)` -> `0,044` (margen del 4,4%):

| método | local 1,25 | empate 6,0 | visitante 13,0 |
|---|---|---|---|
| crudo 1/odds | 0,800 | 0,167 | 0,077 |
| multiplicative | 0,767 | 0,160 | 0,074 |
| additive | 0,785 | 0,152 | 0,062 |
| power | 0,788 | 0,147 | 0,065 |
| shin | 0,781 | 0,154 | 0,065 |

*Multiplicative* deja la victoria visitante un 14% más alta que *shin*. Si el mercado realmente sobrevalora las cuotas largas (suele hacerlo, ver [epl-longshot-bias](https://github.com/hh-bb/epl-longshot-bias)), esa diferencia es todo el *edge*.

### 🧭 Métodos y Conversiones
- `multiplicative`: escala todos los desenlaces por igual. El valor por defecto habitual.
- `additive`: resta el mismo monto a cada uno. Falla en mercados muy desbalanceados, avisa y recorta (*clips*).
- `power`: `p = q ** k`. Reduce más las cuotas largas.
- `shin`: modela una proporción de dinero informado (*insider money*). Suele ser el mejor calibrado de los cuatro en fútbol 1X2.
- Cada método acepta un arreglo `(n, k)`, por lo que una temporada entra en una llamada: `p = o.fair(df[["B365H", "B365D", "B365A"]].to_numpy(), "shin")`.
- Conversiones: `o.fractional_to_decimal("5/2")` (`3,5`), `o.american_to_decimal(-200)` (`1,5`), `o.decimal_to_american(2.5)` (`150`).

### 📁 Estructura del Proyecto
- Paquete `oddsconv` (importado como `import oddsconv as o`)

### ▶️ Cómo Ejecutarlo
`pip install git+[https://github.com/hh-bb/oddsconv](https://github.com/hh-bb/oddsconv)`

`import oddsconv as o`
`odds = [1.25, 6.0, 13.0]`
`o.overround(odds)`
`o.fair(odds, "multiplicative")`
`o.fair(odds, "shin")`
`o.fractional_to_decimal("5/2")`
`o.american_to_decimal(-200)`
`o.decimal_to_american(2.5)`

### ⚠️ Limitaciones y Referencias
- `additive` falla en mercados muy desbalanceados, avisa y recorta.
- Shin, H. S. (1993). Measuring the incidence of insider trading in a market for state-contingent claims. The Economic Journal.
- Štrumbelj, E. (2014). On determining probability forecasts from betting odds. International Journal of Forecasting.

---

<a id="disclaimer--aviso"></a>
## ⚠️ Disclaimer · Aviso
**🇬🇧** Mathematical and odds-conversion utility; not betting or financial advice.

**🇦🇷** Utilidad matemática y de conversión de cuotas; no constituye asesoramiento de apuestas ni financiero.
