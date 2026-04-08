#!/usr/bin/env python3
"""Stress, strain, and structural engineering calculations."""

import math
import sys


# ── Stress & Strain ──────────────────────────────────────────────────────────

def normal_stress(force: float, area: float) -> float:
    """σ = F / A  (Pa when F in N, A in m²)."""
    if area == 0:
        raise ValueError("Cross-sectional area cannot be zero")
    return force / area


def shear_stress(force: float, area: float) -> float:
    """τ = V / A  (Pa when V in N, A in m²)."""
    if area == 0:
        raise ValueError("Cross-sectional area cannot be zero")
    return force / area


def normal_strain(change_in_length: float, original_length: float) -> float:
    """ε = ΔL / L₀  (dimensionless)."""
    if original_length == 0:
        raise ValueError("Original length cannot be zero")
    return change_in_length / original_length


def shear_strain(lateral_displacement: float, height: float) -> float:
    """γ = δ / h  (radians)."""
    if height == 0:
        raise ValueError("Height cannot be zero")
    return lateral_displacement / height


def youngs_modulus(stress: float, strain: float) -> float:
    """E = σ / ε  (Pa)."""
    if strain == 0:
        raise ValueError("Strain cannot be zero")
    return stress / strain


def poissons_ratio(lateral_strain: float, axial_strain: float) -> float:
    """ν = -ε_lateral / ε_axial  (dimensionless)."""
    if axial_strain == 0:
        raise ValueError("Axial strain cannot be zero")
    return -lateral_strain / axial_strain


# ── Beam Calculations ────────────────────────────────────────────────────────

def beam_deflection_simply_supported(
    load: float, length: float, elastic_modulus: float, moment_of_inertia: float
) -> float:
    """Max deflection of a simply-supported beam with central point load.

    δ_max = P·L³ / (48·E·I)
    """
    denom = 48 * elastic_modulus * moment_of_inertia
    if denom == 0:
        raise ValueError("E and I must be nonzero")
    return (load * length**3) / denom


def beam_deflection_cantilever(
    load: float, length: float, elastic_modulus: float, moment_of_inertia: float
) -> float:
    """Max deflection of a cantilever beam with end point load.

    δ_max = P·L³ / (3·E·I)
    """
    denom = 3 * elastic_modulus * moment_of_inertia
    if denom == 0:
        raise ValueError("E and I must be nonzero")
    return (load * length**3) / denom


def bending_stress(moment: float, distance: float, moment_of_inertia: float) -> float:
    """σ = M·y / I  (Pa when M in N·m, y in m, I in m⁴)."""
    if moment_of_inertia == 0:
        raise ValueError("Moment of inertia cannot be zero")
    return (moment * distance) / moment_of_inertia


# ── Section Properties ───────────────────────────────────────────────────────

def moment_of_inertia_rect(width: float, height: float) -> float:
    """I = b·h³ / 12  for a rectangular cross-section (m⁴)."""
    return (width * height**3) / 12


def moment_of_inertia_circle(diameter: float) -> float:
    """I = π·d⁴ / 64  for a solid circular cross-section (m⁴)."""
    return (math.pi * diameter**4) / 64


def moment_of_inertia_hollow_circle(outer_d: float, inner_d: float) -> float:
    """I = π(d_o⁴ - d_i⁴) / 64  for a hollow circular cross-section (m⁴)."""
    return math.pi * (outer_d**4 - inner_d**4) / 64


def section_modulus_rect(width: float, height: float) -> float:
    """S = b·h² / 6  for a rectangular cross-section (m³)."""
    return (width * height**2) / 6


# ── Column Buckling ──────────────────────────────────────────────────────────

def euler_buckling_load(
    elastic_modulus: float, moment_of_inertia: float, length: float, k: float = 1.0
) -> float:
    """P_cr = π²·E·I / (K·L)²  — Euler critical buckling load (N).

    k: effective length factor (1.0 pinned-pinned, 0.5 fixed-fixed,
       0.7 fixed-pinned, 2.0 fixed-free).
    """
    effective_length = k * length
    if effective_length == 0:
        raise ValueError("Effective length cannot be zero")
    return (math.pi**2 * elastic_modulus * moment_of_inertia) / effective_length**2


def slenderness_ratio(length: float, radius_of_gyration: float, k: float = 1.0) -> float:
    """λ = K·L / r  — column slenderness ratio (dimensionless)."""
    if radius_of_gyration == 0:
        raise ValueError("Radius of gyration cannot be zero")
    return (k * length) / radius_of_gyration


# ── Thermal ──────────────────────────────────────────────────────────────────

def thermal_stress(
    elastic_modulus: float, thermal_coeff: float, delta_temp: float
) -> float:
    """σ_th = E·α·ΔT  — stress from constrained thermal expansion (Pa)."""
    return elastic_modulus * thermal_coeff * delta_temp


def thermal_strain(thermal_coeff: float, delta_temp: float) -> float:
    """ε_th = α·ΔT  — free thermal strain (dimensionless)."""
    return thermal_coeff * delta_temp


# ── Pressure Vessels ─────────────────────────────────────────────────────────

def thin_wall_hoop_stress(pressure: float, radius: float, thickness: float) -> float:
    """σ_h = p·r / t  — hoop (circumferential) stress in thin-walled vessel."""
    if thickness == 0:
        raise ValueError("Wall thickness cannot be zero")
    return (pressure * radius) / thickness


def thin_wall_axial_stress(pressure: float, radius: float, thickness: float) -> float:
    """σ_a = p·r / (2·t)  — axial (longitudinal) stress in thin-walled vessel."""
    if thickness == 0:
        raise ValueError("Wall thickness cannot be zero")
    return (pressure * radius) / (2 * thickness)


# ── Factor of Safety ─────────────────────────────────────────────────────────

def factor_of_safety(ultimate_stress: float, applied_stress: float) -> float:
    """FoS = σ_ult / σ_applied."""
    if applied_stress == 0:
        raise ValueError("Applied stress cannot be zero")
    return ultimate_stress / applied_stress


# ── Von Mises ────────────────────────────────────────────────────────────────

def von_mises_2d(sigma_x: float, sigma_y: float, tau_xy: float) -> float:
    """σ_vm = √(σx² - σx·σy + σy² + 3·τxy²)  — 2-D von Mises stress."""
    return math.sqrt(sigma_x**2 - sigma_x * sigma_y + sigma_y**2 + 3 * tau_xy**2)


# ── CLI ──────────────────────────────────────────────────────────────────────

FUNCTIONS = {
    "normal_stress": (normal_stress, "F(N) A(m²)"),
    "shear_stress": (shear_stress, "V(N) A(m²)"),
    "normal_strain": (normal_strain, "ΔL(m) L₀(m)"),
    "shear_strain": (shear_strain, "δ(m) h(m)"),
    "youngs_modulus": (youngs_modulus, "σ(Pa) ε"),
    "poissons_ratio": (poissons_ratio, "ε_lat ε_axial"),
    "beam_deflection_simply_supported": (beam_deflection_simply_supported, "P(N) L(m) E(Pa) I(m⁴)"),
    "beam_deflection_cantilever": (beam_deflection_cantilever, "P(N) L(m) E(Pa) I(m⁴)"),
    "bending_stress": (bending_stress, "M(N·m) y(m) I(m⁴)"),
    "moment_of_inertia_rect": (moment_of_inertia_rect, "b(m) h(m)"),
    "moment_of_inertia_circle": (moment_of_inertia_circle, "d(m)"),
    "moment_of_inertia_hollow_circle": (moment_of_inertia_hollow_circle, "d_o(m) d_i(m)"),
    "section_modulus_rect": (section_modulus_rect, "b(m) h(m)"),
    "euler_buckling_load": (euler_buckling_load, "E(Pa) I(m⁴) L(m) [K]"),
    "slenderness_ratio": (slenderness_ratio, "L(m) r(m) [K]"),
    "thermal_stress": (thermal_stress, "E(Pa) α(1/°C) ΔT(°C)"),
    "thermal_strain": (thermal_strain, "α(1/°C) ΔT(°C)"),
    "thin_wall_hoop_stress": (thin_wall_hoop_stress, "p(Pa) r(m) t(m)"),
    "thin_wall_axial_stress": (thin_wall_axial_stress, "p(Pa) r(m) t(m)"),
    "factor_of_safety": (factor_of_safety, "σ_ult(Pa) σ_applied(Pa)"),
    "von_mises_2d": (von_mises_2d, "σx(Pa) σy(Pa) τxy(Pa)"),
}


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print("Engineering Stress/Strain Calculator")
        print("=" * 50)
        print(f"\nUsage: {sys.argv[0]} <function> <args...>\n")
        print("Available functions:\n")
        for name, (_, args_hint) in sorted(FUNCTIONS.items()):
            print(f"  {name:42s} {args_hint}")
        print(f"\nExample: {sys.argv[0]} normal_stress 5000 0.01")
        sys.exit(0)

    func_name = sys.argv[1]
    if func_name not in FUNCTIONS:
        print(f"Error: Unknown function '{func_name}'")
        print(f"Run '{sys.argv[0]} --help' to see available functions.")
        sys.exit(1)

    func, _ = FUNCTIONS[func_name]
    try:
        args = [float(a) for a in sys.argv[2:]]
        result = func(*args)
        print(f"{result:.6g}")
    except TypeError as e:
        print(f"Error: Wrong number of arguments — {e}")
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
