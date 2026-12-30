"""The same filling with real hydrogen properties instead of an ideal gas. Needs CoolProp and SciPy.

Energy balance without heat loss: m*u = m0*u0 + (m - m0)*h_in. Run from the project folder: python paper/real_gas.py
"""
from pathlib import Path
import sys

from CoolProp.CoolProp import PropsSI
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from bunkering import Fill

V, T0, P1 = 2.0, 300.0, 350e5


def real(p0, tin):
    """End temperature in K and mass in kg. The inlet enthalpy is taken at the pressure in the vessel at the end."""
    m0, u0 = V * PropsSI("D", "P", p0, "T", T0, "Hydrogen"), PropsSI("U", "P", p0, "T", T0, "Hydrogen")
    steps, m, energy, p = 400, m0, m0 * u0, p0

    def rest(t, goal, flow_in):
        mass = V * PropsSI("D", "P", goal, "T", t, "Hydrogen")
        return mass * PropsSI("U", "P", goal, "T", t, "Hydrogen") - energy - (mass - m) * flow_in
    for k in range(1, steps + 1):  # small pressure steps, inlet at the pressure of the vessel
        goal = p0 + (P1 - p0) * k / steps
        flow_in = PropsSI("H", "P", (p + goal) / 2, "T", tin, "Hydrogen")
        t = brentq(rest, 200, 600, args=(goal, flow_in))
        new = V * PropsSI("D", "P", goal, "T", t, "Hydrogen")
        energy += (new - m) * flow_in
        m, p = new, goal
    return t, m


if __name__ == "__main__":
    print("start bar | inlet K | ideal K | ideal kg | real K | real kg")
    for p0, tin in ((5e5, 280), (20e5, 280), (100e5, 280), (20e5, 240), (20e5, 310)):
        f = Fill(V, p0, T0, tin, 0.02)
        s = f.state_at(f.time_to_pressure(P1))
        t, m = real(p0, tin)
        print(f"{p0 / 1e5:.0f} | {tin} | {s.temperature_k:.1f} | {s.mass_kg:.1f} | {t:.1f} | {m:.1f}")
    print("compressibility at 350 bar and 385 K:", round(PropsSI("Z", "P", P1, "T", 385, "Hydrogen"), 3))
