from fractions import Fraction


def fractional_to_decimal(s):
    """'5/2' -> 3.5"""
    num, den = s.split("/")
    return 1 + int(num) / int(den)


def decimal_to_fractional(d, max_den=100):
    f = Fraction(d - 1).limit_denominator(max_den)
    return f"{f.numerator}/{f.denominator}"


def american_to_decimal(a):
    a = float(a)
    if a >= 100:
        return 1 + a / 100
    if a <= -100:
        return 1 + 100 / -a
    raise ValueError(f"american odds must be >= +100 or <= -100, got {a}")


def decimal_to_american(d):
    if d <= 1:
        raise ValueError("decimal odds must be > 1")
    if d >= 2:
        return round((d - 1) * 100)
    return round(-100 / (d - 1))
