# robot-kinematics-RE502

[![CI](https://github.com/Rebbla/robot-kinematics-RE502/actions/workflows/ci.yml/badge.svg)](https://github.com/Rebbla/robot-kinematics-RE502/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/Rebbla/robot-kinematics-RE502)](https://github.com/Rebbla/robot-kinematics-RE502/releases)
[![Python](https://img.shields.io/badge/python-3.10%20%7C%203.12-blue)](https://www.python.org/)

Pustaka Python modular untuk perhitungan kinematika dan odometri robot *differential drive*, dikembangkan sebagai bagian dari **Praktikum 2 — Kolaborasi Tim dan Continuous Integration (CI) dengan GitHub** pada mata kuliah **Arsitektur Sistem Robot Cerdas (RE502)**, Program Studi Teknik Rekayasa Robotika.

---

## Anggota Tim

| Peran | Nama | NIM | Akun GitHub | Kontribusi Utama |
| :--- | :--- | :--- | :--- | :--- |
| **Anggota A (Maintainer)** | Filza Khairi Rahmansyah | 4222401062 | [@Rebbla](https://github.com/Rebbla) | Inisialisasi repositori, `forward`, `integrate_pose`, CI, ruleset, code review, `odometry_from_ticks` (#6), rilis `v1.0.0` & `v1.1.0` |
| **Anggota B (Developer)** | Bintang Andra Nugraha | 4222401079 | [@ndra30305-ops](https://github.com/ndra30305-ops) | Implementasi `inverse` kinematics dan unit test (#2) |
| **Anggota C (Developer)** | Nanik Purwaningrum | 4222401070 | [@nanikpurwaningrum17](https://github.com/nanikpurwaningrum17) | Implementasi `saturate` proporsional (#4), uji quality gate CI, penyelesaian konflik, dan review (#6) |

---

## Fitur Pustaka (`diffdrive.kinematics`)

| Fungsi | Parameter | Keluaran | Deskripsi |
| :--- | :--- | :--- | :--- |
| `forward` | `(v_left, v_right, L)` | `(v, w)` | Menghitung kecepatan linier $v$ (m/s) dan kecepatan sudut $\omega$ (rad/s) dari kecepatan roda kiri dan kanan. |
| `integrate_pose` | `(x, y, theta, v, w, dt)` | `(x, y, theta)` | Memperbarui pose 2D robot $(x, y, \theta)$ menggunakan integrasi Euler selama selang waktu `dt`. |
| `inverse` | `(v, w, L)` | `(v_left, v_right)` | Mengonversi target kecepatan linier $v$ dan sudut $\omega$ menjadi kecepatan roda kiri dan kanan. |
| `saturate` | `(v_left, v_right, v_max)` | `(v_left, v_right)` | Menskalakan kedua kecepatan roda secara proporsional agar tidak melampaui `v_max` tanpa mengubah rasio arah belok. |
| `odometry_from_ticks` | `(ticks_l, ticks_r, ticks_per_rev, wheel_radius, wheel_base)` | `(ds, dtheta)` | Menghitung perpindahan linier `ds` (m) dan perubahan orientasi `dtheta` (rad) dari tick encoder kedua roda, lengkap dengan validasi parameter positif. |

---

## Struktur Repositori

```text
robot-kinematics-RE502/
├── .github/
│   └── workflows/
│       └── ci.yml              # GitHub Actions CI (ruff + pytest pada Python 3.10 & 3.12)
├── diffdrive/
│   ├── __init__.py
│   └── kinematics.py           # Implementasi forward, integrate_pose, inverse, saturate, odometry_from_ticks
├── tests/
│   └── test_kinematics.py      # 8 unit test pytest
├── .gitignore
├── pyproject.toml              # Konfigurasi proyek, pytest, dan ruff
├── requirements-dev.txt        # Dependensi pengembangan (pytest, ruff)
└── README.md
```

---

## Instalasi & Pengujian Lokal

### 1. Clone Repositori
```bash
git clone git@github.com:Rebbla/robot-kinematics-RE502.git
cd robot-kinematics-RE502
```

### 2. Buat Virtual Environment & Pasang Dependensi
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
```

### 3. Jalankan Linter & Unit Test
```bash
ruff check .
pytest -v
```
> **Catatan untuk pengguna ROS 2 di Linux:** Jika variabel lingkungan `PYTHONPATH` dari ROS 2 bentrok dengan plugin `pytest` di `.venv`, jalankan dengan `env -u PYTHONPATH .venv/bin/pytest -v`.

Hasil yang diharapkan: seluruh **8 pengujian lulus** (`8 passed`).

---

## Contoh Penggunaan

```python
from diffdrive.kinematics import (
    forward,
    integrate_pose,
    inverse,
    odometry_from_ticks,
    saturate,
)

L = 0.30  # jarak antar-roda (m)

# Kinematika balik -> saturasi proporsional -> kinematika maju
vl, vr = inverse(0.4, 0.8, L)
vl, vr = saturate(vl, vr, v_max=0.5)
v, w = forward(vl, vr, L)

# Integrasi pose selama dt = 0.1 s
x, y, theta = integrate_pose(0.0, 0.0, 0.0, v, w, dt=0.1)

# Odometri dari pembacaan tick encoder
ds, dtheta = odometry_from_ticks(
    ticks_l=500,
    ticks_r=500,
    ticks_per_rev=1000,
    wheel_radius=0.05,
    wheel_base=L,
)
```

---

## Alur Kerja Kolaborasi & CI

Cabang `main` dilindungi oleh **GitHub Ruleset (`lindungi-main`)**:
1. Setiap perubahan wajib melalui cabang fitur dan **Pull Request**.
2. Seluruh pemeriksaan **GitHub Actions CI** (`ruff check .` dan `pytest -v` pada Python 3.10 & 3.12) harus lulus.
3. Diperlukan minimal **1 persetujuan (*approval*)** dari reviewer sebelum penggabungan (*Create a merge commit*).

---

## Riwayat Rilis (Release Tags)

| Tag | Commit | Perubahan Utama | Tautan |
| :--- | :--- | :--- | :--- |
| **`v1.1.0`** *(Latest)* | `9bae339` | Menambahkan fungsi `odometry_from_ticks()` beserta 3 unit test ([PR #6](https://github.com/Rebbla/robot-kinematics-RE502/pull/6), menutup [Issue #5](https://github.com/Rebbla/robot-kinematics-RE502/issues/5)). | [Release v1.1.0](https://github.com/Rebbla/robot-kinematics-RE502/releases/tag/v1.1.0) |
| **`v1.0.0`** | `55e63ad` | Rilis perdana lengkap: `forward`, `integrate_pose`, `inverse` ([PR #2](https://github.com/Rebbla/robot-kinematics-RE502/pull/2), menutup [Issue #3](https://github.com/Rebbla/robot-kinematics-RE502/issues/3)), dan `saturate` proporsional ([PR #4](https://github.com/Rebbla/robot-kinematics-RE502/pull/4)). | [Release v1.0.0](https://github.com/Rebbla/robot-kinematics-RE502/releases/tag/v1.0.0) |
