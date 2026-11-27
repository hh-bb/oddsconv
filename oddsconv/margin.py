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
