import math

import pytest

from diffdrive.kinematics import forward, integrate_pose, inverse, saturate

L = 0.30  # jarak antar-roda (m)


def test_maju_lurus():
    v, w = forward(0.5, 0.5, L)
    assert v == pytest.approx(0.5)
    assert w == pytest.approx(0.0)


def test_putar_di_tempat():
    v, w = forward(-0.15, 0.15, L)
    assert v == pytest.approx(0.0)
    assert w == pytest.approx(1.0)


def test_integrasi_seperempat_lingkaran():
    x = y = th = 0.0
    for _ in range(1000):  # w = pi/2 rad/s selama 1 s
        x, y, th = integrate_pose(x, y, th, 0.0, math.pi / 2, 0.001)
    assert th == pytest.approx(math.pi / 2, abs=1e-6)


def test_inverse_kebalikan_forward():
    vl, vr = inverse(0.4, 0.8, L)
    v, w = forward(vl, vr, L)
    assert (v, w) == (pytest.approx(0.4), pytest.approx(0.8))

def test_saturate_dalam_batas():
    assert saturate(0.5, -1.0, 1.0) == 0.5


def test_saturate_melebihi_batas_maksimum():
    assert saturate(2.0, -1.0, 1.0) == 1.0


def test_saturate_di_bawah_batas_minimum():
    assert saturate(-2.0, -1.0, 1.0) == -1.0


def test_saturate_nilai_nol():
    assert saturate(0.0, -1.0, 1.0) == 0.0
