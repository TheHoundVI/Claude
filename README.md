# Engineering Calculation Scripts

Command-line Python tools for common engineering calculations. No dependencies beyond the Python 3 standard library.

## Scripts

### `stress_strain.py` — Structural & Mechanical Calculations

21 functions covering core engineering mechanics:

| Category | Functions | Key Formulas |
|---|---|---|
| **Stress & Strain** | `normal_stress`, `shear_stress`, `normal_strain`, `shear_strain`, `youngs_modulus`, `poissons_ratio` | σ = F/A, ε = ΔL/L₀, E = σ/ε |
| **Beams** | `beam_deflection_simply_supported`, `beam_deflection_cantilever`, `bending_stress` | δ = PL³/48EI, σ = My/I |
| **Section Properties** | `moment_of_inertia_rect`, `moment_of_inertia_circle`, `moment_of_inertia_hollow_circle`, `section_modulus_rect` | I = bh³/12, I = πd⁴/64 |
| **Column Buckling** | `euler_buckling_load`, `slenderness_ratio` | P_cr = π²EI/(KL)² |
| **Thermal** | `thermal_stress`, `thermal_strain` | σ = EαΔT |
| **Pressure Vessels** | `thin_wall_hoop_stress`, `thin_wall_axial_stress` | σ_h = pr/t |
| **Failure Criteria** | `factor_of_safety`, `von_mises_2d` | FoS = σ_ult/σ, σ_vm = √(σx²-σxσy+σy²+3τ²) |

#### Usage

```bash
# Normal stress: 5000 N over 0.01 m²
python3 stress_strain.py normal_stress 5000 0.01
# → 500000

# Cantilever deflection: 1 kN load, 2 m span, steel (E=200 GPa), I=8.33e-6 m⁴
python3 stress_strain.py beam_deflection_cantilever 1000 2.0 200e9 8.33e-6
# → 0.0016004

# Euler buckling load with K=0.7 (fixed-pinned)
python3 stress_strain.py euler_buckling_load 200e9 8.33e-6 3.0 0.7
# → 3.72881e+06

# Von Mises equivalent stress
python3 stress_strain.py von_mises_2d 100e6 50e6 30e6
# → 1.00995e+08

# List all available functions
python3 stress_strain.py --help
```

---

### `unit_convert.py` — Engineering Unit Converter

Converts between 100+ units across 15 categories:

| Category | Units |
|---|---|
| **Length** | m, mm, cm, km, in, ft, yd, mi, um, nm, mil |
| **Force** | N, kN, MN, lbf, kip, kgf, dyn |
| **Pressure / Stress** | Pa, kPa, MPa, GPa, psi, ksi, bar, mbar, atm, torr, mmHg, inHg |
| **Mass** | kg, g, mg, lb, oz, slug, tonne, ton_us |
| **Area** | m2, mm2, cm2, in2, ft2 |
| **Volume** | m3, L, mL, cm3, in3, ft3, gal_us, gal_uk |
| **Torque** | N.m, kN.m, lbf.ft, lbf.in, kgf.m |
| **Energy** | J, kJ, MJ, cal, kcal, BTU, kWh, ft.lbf, eV |
| **Power** | W, kW, MW, hp, BTU/h, ft.lbf/s |
| **Density** | kg/m3, g/cm3, lb/ft3, lb/in3 |
| **Velocity** | m/s, km/h, mph, ft/s, knot |
| **Angular Velocity** | rad/s, deg/s, rpm, Hz |
| **Moment of Inertia** | m4, mm4, cm4, in4, ft4 |
| **Temperature** | K, C, F, R |

#### Usage

```bash
# Pressure: MPa to psi
python3 unit_convert.py 100 MPa psi
# → 100 MPa = 14503.8 psi

# Temperature: Fahrenheit to Celsius
python3 unit_convert.py 72 F C
# → 72 F = 22.2222 C

# Force: kip to Newtons
python3 unit_convert.py 1 kip N
# → 1 kip = 4448.22 N

# Length: inches to millimeters
python3 unit_convert.py 0.375 in mm
# → 0.375 in = 9.525 mm

# List all available units
python3 unit_convert.py --help
```

## Using as a Library

Both scripts can be imported directly into other Python code:

```python
from stress_strain import normal_stress, euler_buckling_load, von_mises_2d
from unit_convert import convert

# Calculate stress in psi
stress_pa = normal_stress(force=5000, area=0.01)
stress_psi = convert(stress_pa, "Pa", "psi")
print(f"{stress_psi:.1f} psi")  # → 72.519 psi

# Check if a column will buckle
p_critical = euler_buckling_load(
    elastic_modulus=200e9,   # steel
    moment_of_inertia=8.33e-6,
    length=3.0,
    k=1.0                   # pinned-pinned
)
print(f"Buckling load: {p_critical/1000:.1f} kN")
```

## Requirements

- Python 3.6+
- No external dependencies
