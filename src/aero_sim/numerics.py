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


def kinetic_energy(mass: float, vel: float, dtype: type[np.floating]) -> float:
    m = dtype(mass)
    v = dtype(vel)
    half = dtype(0.5)
    energy = dtype(half * m * dtype(v ** 2))
    return float(energy)


def forward_diff_velocity(
        t: float,
        h: float,
        accel: float,
        dtype: type[np.floating]
    ) -> float:
    t_val = dtype(t)
    step = dtype(h)
    a = dtype(accel)
    half = dtype(0.5)
    t_next = dtype(t_val + step) 
    z_now = dtype(half * a * dtype(t_val ** 2))
    z_next = dtype(half * a * dtype(t_next ** 2))
    dz = dtype(z_next - z_now)
    v_est = dtype(dz / step)
    return float(v_est)

# print(forward_diff_velocity(t = 10.0, h = 0.1, accel = 40.0 , dtype = np.float64))

