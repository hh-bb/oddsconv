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
    """Subtract the same amount from every outcome."""
    q = implied(odds)
    n = q.shape[-1]
    return q - (q.sum(axis=-1, keepdims=True) - 1) / n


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
