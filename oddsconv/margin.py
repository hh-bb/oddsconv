import numpy as np


def implied(odds):
    """Raw implied probabilities from decimal odds. They sum to more than 1, the excess is the bookmaker margin."""
    return 1 / np.asarray(odds, dtype=float)


def overround(odds):
    return implied(odds).sum(axis=-1) - 1
