"""Checking IEEE 754 floating-point precision."""

import numpy as np


def detect_clock_freeze(start_time: float, dt: float, dtype: type[np.floating]) -> bool:
    t = dtype(start_time)
    step = dtype(dt)
    next_t = dtype(t + step)
    return bool(next_t == t)


def compute_machine_epsilon(dtype: type[np.floating]) -> float:
    one = dtype(1.0)
    two = dtype(2.0)
    eps = dtype(1.0)
    while dtype(one + dtype(eps / two)) != one:
        eps = dtype(eps / two)
    return float(eps)