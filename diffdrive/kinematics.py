import math
import os


def forward(v_left: float, v_right: float, L: float) -> tuple[float, float]:
    v = (v_right + v_left) / 2
    w = (v_right - v_left) / L
    return v, w


def integrate_pose(
    x: float, y: float, theta: float,
    v: float, w: float, dt: float
) -> tuple[float, float, float]:
    x += v * math.cos(theta) * dt
    y += v * math.sin(theta) * dt
    theta += w * dt
    return x, y, theta


def inverse(v: float, w: float, L: float) -> tuple[float, float]:
    v_left = v - (w * L / 2)
    v_right = v + (w * L / 2)
    return v_left, v_right


def saturate(
    v_left: float, v_right: float, v_max: float
) -> tuple[float, float]:
    """Skalakan kedua roda secara proporsional agar tidak melebihi v_max."""
    peak = max(abs(v_left), abs(v_right))

    if peak <= v_max:
        return v_left, v_right

    k = v_max / peak
    return v_left * k, v_right * k