#!/usr/bin/env python3
"""Engineering unit conversion tool.

Covers length, force, pressure/stress, temperature, mass, area, volume,
torque, energy, power, density, velocity, and angular velocity.
"""

import math
import sys

# ── Conversion tables ────────────────────────────────────────────────────────
# Each category maps unit names to a base-unit multiplier.
# To convert A → B: value * (factor_A / factor_B).
# Temperature is handled separately (non-linear).

CATEGORIES = {
    "length": {
        "m": 1.0,
        "mm": 1e-3,
        "cm": 1e-2,
        "km": 1e3,
        "in": 0.0254,
        "ft": 0.3048,
        "yd": 0.9144,
        "mi": 1609.344,
        "um": 1e-6,      # micrometre
        "nm": 1e-9,      # nanometre
        "mil": 2.54e-5,   # thousandth of an inch
    },
    "force": {
        "N": 1.0,
        "kN": 1e3,
        "MN": 1e6,
        "lbf": 4.44822,
        "kip": 4448.22,   # 1000 lbf
        "kgf": 9.80665,
        "dyn": 1e-5,
    },
    "pressure": {
        "Pa": 1.0,
        "kPa": 1e3,
        "MPa": 1e6,
        "GPa": 1e9,
        "psi": 6894.757,
        "ksi": 6.894757e6,
        "bar": 1e5,
        "mbar": 100.0,
        "atm": 101325.0,
        "torr": 133.322,
        "mmHg": 133.322,
        "inHg": 3386.39,
    },
    "mass": {
        "kg": 1.0,
        "g": 1e-3,
        "mg": 1e-6,
        "lb": 0.453592,
        "oz": 0.0283495,
        "slug": 14.5939,
        "tonne": 1e3,       # metric ton
        "ton_us": 907.185,  # US short ton
    },
    "area": {
        "m2": 1.0,
        "mm2": 1e-6,
        "cm2": 1e-4,
        "in2": 6.4516e-4,
        "ft2": 0.092903,
    },
    "volume": {
        "m3": 1.0,
        "L": 1e-3,
        "mL": 1e-6,
        "cm3": 1e-6,
        "in3": 1.6387e-5,
        "ft3": 0.0283168,
        "gal_us": 3.78541e-3,
        "gal_uk": 4.54609e-3,
    },
    "torque": {
        "N.m": 1.0,
        "kN.m": 1e3,
        "lbf.ft": 1.35582,
        "lbf.in": 0.112985,
        "kgf.m": 9.80665,
    },
    "energy": {
        "J": 1.0,
        "kJ": 1e3,
        "MJ": 1e6,
        "cal": 4.184,
        "kcal": 4184.0,
        "BTU": 1055.06,
        "kWh": 3.6e6,
        "ft.lbf": 1.35582,
        "eV": 1.60218e-19,
    },
    "power": {
        "W": 1.0,
        "kW": 1e3,
        "MW": 1e6,
        "hp": 745.7,        # mechanical horsepower
        "BTU/h": 0.293071,
        "ft.lbf/s": 1.35582,
    },
    "density": {
        "kg/m3": 1.0,
        "g/cm3": 1000.0,
        "lb/ft3": 16.0185,
        "lb/in3": 27679.9,
    },
    "velocity": {
        "m/s": 1.0,
        "km/h": 1 / 3.6,
        "mph": 0.44704,
        "ft/s": 0.3048,
        "knot": 0.514444,
    },
    "angular_velocity": {
        "rad/s": 1.0,
        "deg/s": math.pi / 180,
        "rpm": math.pi / 30,
        "Hz": 2 * math.pi,
    },
    "moment_of_inertia": {
        "m4": 1.0,
        "mm4": 1e-12,
        "cm4": 1e-8,
        "in4": 4.162314e-7,
        "ft4": 8.63097e-3,
    },
}


# ── Temperature (non-linear) ────────────────────────────────────────────────

def _temp_to_kelvin(value: float, unit: str) -> float:
    if unit == "K":
        return value
    if unit == "C":
        return value + 273.15
    if unit == "F":
        return (value - 32) * 5 / 9 + 273.15
    if unit == "R":
        return value / 1.8
    raise ValueError(f"Unknown temperature unit: {unit}")


def _kelvin_to(value_k: float, unit: str) -> float:
    if unit == "K":
        return value_k
    if unit == "C":
        return value_k - 273.15
    if unit == "F":
        return (value_k - 273.15) * 9 / 5 + 32
    if unit == "R":
        return value_k * 1.8
    raise ValueError(f"Unknown temperature unit: {unit}")


TEMP_UNITS = {"K", "C", "F", "R"}


# ── Conversion engine ───────────────────────────────────────────────────────

def convert(value: float, from_unit: str, to_unit: str) -> float:
    """Convert *value* from *from_unit* to *to_unit*."""
    # Temperature special case
    if from_unit in TEMP_UNITS or to_unit in TEMP_UNITS:
        if from_unit not in TEMP_UNITS or to_unit not in TEMP_UNITS:
            raise ValueError(
                f"Cannot mix temperature unit with non-temperature unit"
            )
        return _kelvin_to(_temp_to_kelvin(value, from_unit), to_unit)

    # Find category
    for cat_name, units in CATEGORIES.items():
        if from_unit in units and to_unit in units:
            return value * (units[from_unit] / units[to_unit])

    # Check if units exist in different categories
    from_cat = next((c for c, u in CATEGORIES.items() if from_unit in u), None)
    to_cat = next((c for c, u in CATEGORIES.items() if to_unit in u), None)
    if from_cat and to_cat and from_cat != to_cat:
        raise ValueError(
            f"Incompatible categories: '{from_unit}' is {from_cat}, "
            f"'{to_unit}' is {to_cat}"
        )
    raise ValueError(
        f"Unknown unit(s): '{from_unit}' and/or '{to_unit}'. "
        f"Run with --help to see available units."
    )


# ── CLI ──────────────────────────────────────────────────────────────────────

def _print_units():
    print("Engineering Unit Converter")
    print("=" * 50)
    print(f"\nUsage: {sys.argv[0]} <value> <from_unit> <to_unit>\n")
    print("Available units by category:\n")
    for cat, units in sorted(CATEGORIES.items()):
        print(f"  {cat}: {', '.join(sorted(units))}")
    print(f"  temperature: {', '.join(sorted(TEMP_UNITS))}")
    print(f"\nExample: {sys.argv[0]} 100 MPa psi")


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        _print_units()
        sys.exit(0)

    if len(sys.argv) != 4:
        print("Error: Expected 3 arguments — <value> <from_unit> <to_unit>")
        print(f"Run '{sys.argv[0]} --help' for usage.")
        sys.exit(1)

    try:
        value = float(sys.argv[1])
    except ValueError:
        print(f"Error: '{sys.argv[1]}' is not a valid number")
        sys.exit(1)

    from_unit = sys.argv[2]
    to_unit = sys.argv[3]

    try:
        result = convert(value, from_unit, to_unit)
        print(f"{value:g} {from_unit} = {result:.6g} {to_unit}")
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
