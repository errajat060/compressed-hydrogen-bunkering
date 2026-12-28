"""Run one single-threaded MATLAB session and compare its output with Python."""

import math
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from bunkering import Fill


CASES = {
    "example": (2, 20e5, 300, 280, 0.02, 350e5, 4124, 1.4),
    "zero": (2, 20e5, 300, 280, 0.02, 20e5, 4124, 1.4),
    "cooling": (2, 20e5, 300, 150, 0.02, 100e5, 4124, 1.4),
    "fast": (2, 20e5, 300, 280, 0.04, 100e5, 4124, 1.4),
    "custom": (1.2, 10e5, 320, 260, 0.01, 120e5, 4100, 1.3),
}


def main():
    matlab = sys.argv[1] if len(sys.argv) > 1 else "matlab"
    env = os.environ.copy()
    env.update(OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
    result = subprocess.run(
        [matlab, "-singleCompThread", "-batch", "addpath('matlab'); check_bunkering"],
        cwd=ROOT, env=env, text=True, capture_output=True, timeout=300,
    )
    print(result.stdout, end="")
    if result.stderr:
        print(result.stderr, file=sys.stderr, end="")
    result.check_returncode()
    seen = set()
    for line in result.stdout.splitlines():
        if not line.startswith("CASE:"):
            continue
        name, *numbers = line[5:].split(",")
        if name not in CASES or name in seen or len(numbers) != 5:
            raise AssertionError(f"Unexpected MATLAB case: {line}")
        seen.add(name)
        volume, p0, t0, tin, flow, target, gas_constant, gamma = CASES[name]
        fill = Fill(volume, p0, t0, tin, flow, gas_constant, gamma)
        state = fill.state_at(fill.time_to_pressure(target))
        expected = (state.time_s, state.mass_kg, state.temperature_k,
                    state.pressure_pa, state.internal_energy_j)
        for field, actual, reference in zip(
            ("time_s", "mass_kg", "temperature_k", "pressure_pa", "internal_energy_j"),
            map(float, numbers), expected,
        ):
            if not math.isclose(actual, reference, rel_tol=1e-11, abs_tol=1e-9):
                raise AssertionError(f"{name} {field}: MATLAB {actual}, Python {reference}")
    if seen != set(CASES) or "INVALID_INPUT_CHECKS:passed" not in result.stdout.splitlines():
        raise AssertionError("MATLAB did not complete all checks")
    print("All five MATLAB cases agree with Python (relative tolerance 1e-11).")


if __name__ == "__main__":
    main()
