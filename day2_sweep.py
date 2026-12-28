import numpy as np

from aero_sim.numerics import forward_diff_velocity

t = 10.0
accel = 20.0
v_true = accel * t
for k in range(1, 17):
    h = 10.0 ** (-k)
    v_est = forward_diff_velocity(t, h, accel, np.float64)
    err = abs(v_est - v_true)
    v_est_32 = forward_diff_velocity(t, h, accel, np.float32)
    err_32 = abs(v_est_32 - v_true)

    print(f"h = {h:.1e}, v_est = {v_est:.6f}, err = {err:.3e}")
    print(f"h = {h:.1e}, v_est_32 = {v_est_32:.6f}, err_32 = {err_32:.3e}")
