import math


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


def odometry_from_ticks(
    ticks_l: int,
    ticks_r: int,
    ticks_per_rev: int,
    wheel_radius: float,
    wheel_base: float,
) -> tuple[float, float]:
    """Hitung perpindahan linier ds (m) dan perubahan sudut dtheta (rad) dari tick encoder."""
    if ticks_per_rev <= 0 or wheel_radius <= 0 or wheel_base <= 0:
        raise ValueError("ticks_per_rev, wheel_radius, dan wheel_base harus bernilai positif")

    meters_per_tick = (2.0 * math.pi * wheel_radius) / ticks_per_rev
    d_left = ticks_l * meters_per_tick
    d_right = ticks_r * meters_per_tick

    ds = (d_right + d_left) / 2.0
    dtheta = (d_right - d_left) / wheel_base
    return ds, dtheta