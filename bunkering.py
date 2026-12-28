"""Ideal-gas, adiabatic filling of a rigid vessel; educational use only."""

from dataclasses import dataclass
import math


def _positive_finite(name: str, value: float) -> None:
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be finite and positive")


@dataclass(frozen=True)
class Fill:
    volume_m3: float
    initial_pressure_pa: float
    initial_temperature_k: float
    inlet_temperature_k: float
    mass_flow_kg_s: float
    gas_constant_j_kg_k: float = 4124.0
    heat_capacity_ratio: float = 1.4

    def __post_init__(self) -> None:
        for name, value in vars(self).items():
            _positive_finite(name, value)
        if self.heat_capacity_ratio <= 1:
            raise ValueError("heat_capacity_ratio must be greater than 1")

    @property
    def cv(self) -> float:
        return self.gas_constant_j_kg_k / (self.heat_capacity_ratio - 1)

    @property
    def cp(self) -> float:
        return self.heat_capacity_ratio * self.cv

    @property
    def initial_mass_kg(self) -> float:
        return (self.initial_pressure_pa * self.volume_m3
                / (self.gas_constant_j_kg_k * self.initial_temperature_k))

    def state_at(self, time_s: float) -> "State":
        if not math.isfinite(time_s) or time_s < 0:
            raise ValueError("time_s must be finite and nonnegative")
        added_mass = self.mass_flow_kg_s * time_s
        mass = self.initial_mass_kg + added_mass
        energy = (self.initial_mass_kg * self.cv * self.initial_temperature_k
                  + added_mass * self.cp * self.inlet_temperature_k)
        temperature = energy / (mass * self.cv)
        pressure = mass * self.gas_constant_j_kg_k * temperature / self.volume_m3
        if not all(math.isfinite(x) for x in (mass, energy, temperature, pressure)):
            raise ValueError("calculation exceeds floating-point range")
        return State(time_s, mass, temperature, pressure, energy)

    def time_to_pressure(self, target_pressure_pa: float) -> float:
        _positive_finite("target_pressure_pa", target_pressure_pa)
        if target_pressure_pa < self.initial_pressure_pa:
            raise ValueError("target pressure must be at least the initial pressure")
        added_energy = ((target_pressure_pa - self.initial_pressure_pa)
                        * self.volume_m3 / (self.heat_capacity_ratio - 1))
        time_s = added_energy / (self.mass_flow_kg_s * self.cp * self.inlet_temperature_k)
        if not math.isfinite(time_s):
            raise ValueError("calculation exceeds floating-point range")
        return time_s


@dataclass(frozen=True)
class State:
    time_s: float
    mass_kg: float
    temperature_k: float
    pressure_pa: float
    internal_energy_j: float


def main() -> None:
    fill = Fill(volume_m3=2.0, initial_pressure_pa=20e5,
                initial_temperature_k=300.0, inlet_temperature_k=280.0,
                mass_flow_kg_s=0.02)
    target_pa = 350e5
    initial = fill.state_at(0)
    final = fill.state_at(fill.time_to_pressure(target_pa))
    print("Illustrative ideal-gas calculation; not for engineering or safety decisions.")
    print(f"Initial: {initial.mass_kg:.3f} kg, {initial.pressure_pa / 1e5:.1f} bar(a), "
          f"{initial.temperature_k:.1f} K")
    print(f"Target:  {final.mass_kg:.3f} kg, {final.pressure_pa / 1e5:.1f} bar(a), "
          f"{final.temperature_k:.1f} K")
    print(f"Added:   {final.mass_kg - initial.mass_kg:.3f} kg in {final.time_s / 60:.2f} min")


if __name__ == "__main__":
    main()
