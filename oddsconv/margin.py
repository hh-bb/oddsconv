import warnings

import numpy as np


def implied(odds):
    """Raw implied probabilities from decimal odds. They sum to more than 1, the excess is the bookmaker margin."""
    return 1 / np.asarray(odds, dtype=float)


def overround(odds):
    return implied(odds).sum(axis=-1) - 1


def multiplicative(odds):
    """Scale every implied prob by the same factor. The usual default, and the one that ignores favourite-longshot bias."""
    q = implied(odds)
    return q / q.sum(axis=-1, keepdims=True)


def additive(odds):
    """Subtract the same amount from every outcome.

    On very lopsided markets this pushes the longshot below zero. When that happens the
    outcome is floored at a tiny value and the rest renormalised, and a warning is raised,
    because at that point you probably want power or shin instead.
    """
    q = implied(odds)
    n = q.shape[-1]
    p = q - (q.sum(axis=-1, keepdims=True) - 1) / n
    if (p <= 0).any():
        warnings.warn("additive method gave non-positive probabilities, clipping. Consider 'shin'.", stacklevel=2)
        p = np.clip(p, 1e-6, None)
        p = p / p.sum(axis=-1, keepdims=True)
    return p


def _bisect(f, lo, hi, n, iters=60):
    # solves f(x) = 0 for n rows at once, f must be decreasing in x
    lo = np.full(n, lo, dtype=float)
    hi = np.full(n, hi, dtype=float)
    for _ in range(iters):
        mid = (lo + hi) / 2
        pos = f(mid) > 0
        lo = np.where(pos, mid, lo)
        hi = np.where(pos, hi, mid)
    return (lo + hi) / 2


def power(odds):
    """p_i = q_i ** k with k chosen so the probs sum to 1. Shrinks longshots more than favourites."""
    q = implied(odds)
    single = q.ndim == 1
    q2 = np.atleast_2d(q)
    k = _bisect(lambda k: (q2 ** k[:, None]).sum(-1) - 1, 1.0, 10.0, len(q2))
    p = q2 ** k[:, None]
    return p[0] if single else p


def _shin_probs(q2, z):
    s = q2.sum(-1, keepdims=True)
    z = z[:, None]
    return (np.sqrt(z**2 + 4 * (1 - z) * q2**2 / s) - z) / (2 * (1 - z))


def shin(odds, return_z=False):
    """Shin (1993): assumes a share z of money comes from insiders and prices that in.
    Usually the best calibrated of the simple methods on football 1X2 markets.
    """
    q = implied(odds)
    single = q.ndim == 1
    q2 = np.atleast_2d(q)
    z = _bisect(lambda z: _shin_probs(q2, z).sum(-1) - 1, 0.0, 0.5, len(q2))
    p = _shin_probs(q2, z)
    p = p / p.sum(-1, keepdims=True)  # clean up bisection rounding
    if single:
        p, z = p[0], z[0]
    return (p, z) if return_z else p


METHODS = {"multiplicative": multiplicative, "additive": additive, "power": power, "shin": shin}


def fair(odds, method="shin"):
    try:
        return METHODS[method](odds)
    except KeyError:
        raise ValueError(f"unknown method {method!r}, pick one of {sorted(METHODS)}") from None
