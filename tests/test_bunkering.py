import math
import unittest
from dataclasses import replace

from bunkering import Fill


class FillTests(unittest.TestCase):
    def setUp(self):
        self.fill = Fill(2.0, 20e5, 300.0, 280.0, 0.02)

    def test_initial_state(self):
        state = self.fill.state_at(0)
        self.assertAlmostEqual(state.pressure_pa, self.fill.initial_pressure_pa)
        self.assertAlmostEqual(state.temperature_k, self.fill.initial_temperature_k)
        self.assertAlmostEqual(state.mass_kg, 20e5 * 2.0 / (4124.0 * 300.0))

    def test_mass_energy_and_equation_of_state(self):
        t = 600
        state = self.fill.state_at(t)
        m0 = self.fill.initial_mass_kg
        self.assertAlmostEqual(state.mass_kg, m0 + 0.02 * t)
        self.assertAlmostEqual(
            state.internal_energy_j - m0 * self.fill.cv * 300.0,
            0.02 * t * self.fill.cp * 280.0,
        )
        self.assertAlmostEqual(
            state.pressure_pa * self.fill.volume_m3,
            state.mass_kg * self.fill.gas_constant_j_kg_k * state.temperature_k,
        )

    def test_target_and_zero_duration(self):
        self.assertEqual(self.fill.time_to_pressure(self.fill.initial_pressure_pa), 0)
        target = 350e5
        expected_time = ((target - 20e5) * 2.0
                         / (1.4 * 4124.0 * 280.0 * 0.02))
        time = self.fill.time_to_pressure(target)
        self.assertAlmostEqual(time, expected_time)
        self.assertAlmostEqual(self.fill.state_at(time).pressure_pa, target)

    def test_flow_rate_changes_time_not_target_state(self):
        faster = replace(self.fill, mass_flow_kg_s=0.04)
        target = 100e5
        time = self.fill.time_to_pressure(target)
        fast_time = faster.time_to_pressure(target)
        self.assertAlmostEqual(fast_time, time / 2)
        self.assertAlmostEqual(faster.state_at(fast_time).temperature_k,
                               self.fill.state_at(time).temperature_k)
        self.assertAlmostEqual(faster.state_at(fast_time).mass_kg,
                               self.fill.state_at(time).mass_kg)

    def test_invalid_inputs(self):
        for field in vars(self.fill):
            for value in (0, -1, math.nan, math.inf):
                with self.subTest(field=field, value=value):
                    with self.assertRaises(ValueError):
                        replace(self.fill, **{field: value})
        with self.assertRaises(ValueError):
            replace(self.fill, heat_capacity_ratio=1)
        for time in (-1, math.nan, math.inf):
            with self.assertRaises(ValueError):
                self.fill.state_at(time)
        for target in (0, -1, math.nan, math.inf, 19e5):
            with self.assertRaises(ValueError):
                self.fill.time_to_pressure(target)


if __name__ == "__main__":
    unittest.main()
