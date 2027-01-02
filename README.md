# Why does a hydrogen vessel get hot when it is filled?

**Rajat Kumar**, M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg

**Portfolio and contact:** [Energy modelling projects](https://github.com/errajat060/energy-modelling-projects) · [Website](https://errajat060.github.io/energy-modelling-projects/) · [LinkedIn](https://www.linkedin.com/in/rajat-k-914028201/) · [ResearchGate](https://www.researchgate.net/profile/Rajat-Kumar-88) · [ORCID](https://orcid.org/0009-0009-8115-8099)

<a href="https://errajat060.github.io/energy-modelling-projects/#watch-compressed-hydrogen-bunkering"><img src="https://errajat060.github.io/energy-modelling-projects/scenes/compressed-hydrogen-bunkering.svg" width="560" alt="Moving drawing. Hydrogen flows into the vessel. The gas inside is pressed together and warms up. At 350 bar it has 385 K, or 396 K with real gas properties."></a>

**[Watch how it works in three steps](https://errajat060.github.io/energy-modelling-projects/#watch-compressed-hydrogen-bunkering)** · [Interactive hub with all projects and case studies](https://errajat060.github.io/energy-modelling-projects/hub/)

**Read this study on one page:** [English](https://errajat060.github.io/compressed-hydrogen-bunkering/) · [Deutsch](https://errajat060.github.io/compressed-hydrogen-bunkering/de/) · [Italiano](https://errajat060.github.io/compressed-hydrogen-bunkering/it/). The page can also read itself aloud.

**A real project on this topic:** [the planned ammonia terminal in Wilhelmshaven](https://errajat060.github.io/energy-modelling-projects/hub/#case-wilhelmshaven). It belongs to other companies. My case study has the published facts, sources and one calculation.

[![Tests](https://github.com/errajat060/compressed-hydrogen-bunkering/actions/workflows/tests.yml/badge.svg)](https://github.com/errajat060/compressed-hydrogen-bunkering/actions/workflows/tests.yml)
[![Animated page](https://img.shields.io/badge/open-animated%20page-d9730d)](https://errajat060.github.io/compressed-hydrogen-bunkering/)
[![Paper: PDF](https://img.shields.io/badge/paper-PDF-b31b1b)](paper/paper.pdf)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0009--8115--8099-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0009-8115-8099)
[![Portfolio](https://errajat060.github.io/energy-modelling-projects/badge.svg)](https://errajat060.github.io/energy-modelling-projects/)

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](bunkering.py)
[![MATLAB](https://img.shields.io/badge/MATLAB-e16737)](matlab)

An independent, educational ideal-gas model of a single rigid vessel filling from a prescribed inlet. The calculation illustrates mass and energy balances, not a practical bunkering design.

**Important:** There is **no measured validation**. This simplified model is **not for real-world safety, operational, engineering design, or sizing decisions**. Hydrogen can deviate substantially from ideal-gas behavior at high pressure; the illustrative 350 bar case is deliberately not a reliable prediction.

![Animated chart: the hydrogen warms from 300 to 385 K while the vessel fills in 34 minutes](figures/animation.gif)

*`python animate.py` draws this figure from the model. It needs Matplotlib.*

**Skills shown here:** mass and energy balances of a filling vessel, ideal gas checked against real gas properties (CoolProp), the same model in Python and MATLAB, automated tests.

## New to the topic? Start here

Fill a bottle with gas quickly and it gets warm, because the incoming gas pushes on the gas that is already inside. This model follows the mass, temperature and pressure of one hydrogen vessel while it fills.

**Guess first:** Hydrogen flows in at 280 K, colder than the 300 K in the vessel. Does the vessel cool down?

<details>
<summary>Show the answer</summary>

No. In this model it warms to 385 K. The flow work of the incoming gas is turned into heat, and no heat can leave the vessel.

</details>

## Results

| Example | Start | End |
|---|---:|---:|
| Pressure, bar absolute | 20 | 350 |
| Temperature, K | 300 | 385.2 |
| Hydrogen in the vessel, kg | 3.2 | 44.1 |

Filling the 2 m³ vessel at 0.02 kg/s takes 34 minutes.

These numbers come from the example in this repository, not from a real plant.

**Checked with real hydrogen properties:** the ideal gas is a clear simplification at 350 bar. With properties from [CoolProp](http://www.coolprop.org) the same filling ends at 395.8 K and only 36.6 kg fit in, 17 % less than above. `python paper/real_gas.py` repeats this check.

The [short paper](paper/paper.pdf) (PDF, two pages and code) explains the method, the results and the limits. It is not peer reviewed.

## Run it

Requires Python 3.10 or later; there are no third-party dependencies. From this folder:

```sh
python3 bunkering.py
python3 -m unittest discover -s tests -v
```

The runnable example assumes a 2 m³ vessel, initially at 20 bar absolute and 300 K, supplied at 280 K and a constant 0.02 kg/s until 350 bar absolute. All values are illustrative assumptions, **not measurements**.

### MATLAB comparison

The independent implementation in `matlab/bunkering.m` evaluates the same model at a target pressure. Its arguments are volume, initial pressure, initial temperature, inlet temperature, mass flow, target pressure, specific gas constant and heat-capacity ratio, in the SI units described below. It returns time, mass, temperature, pressure and internal energy. MATLAB requires a separately licensed installation; it is not a Python dependency.

To run one headless, single-computational-thread MATLAB session and compare five cases and invalid-input handling with Python, use the actual path to your MATLAB executable:

```sh
python3 tests/compare_matlab.py /Applications/MATLAB_R2026b.app/bin/matlab
```

The example, zero-duration, cooling, faster-flow and custom-property cases agreed with Python using MATLAB 26.2.0.3386108 (R2026b), to a relative tolerance of 1e-11. This is a cross-check of implementations, **not empirical validation**.

## Model and solution

Use SI units in the API: volume in m³, absolute pressure in Pa, temperature in K, mass flow in kg/s and time in seconds. A constant hydrogen specific gas constant of 4124 J/(kg K) and heat-capacity ratio of 1.4 are illustrative approximations. The model assumes a well-mixed ideal gas, constant heat capacities and inlet temperature, fixed vessel volume, constant incoming mass flow and an adiabatic vessel. It neglects changes in kinetic and potential energy, wall thermal mass and heat transfer, pressure losses, upstream supply limits, spatial gradients, real-gas effects and all control and safety systems. It does not assess whether the prescribed mass flow is physically achievable.

Let `m0 = P0 V / (R T0)`, `cv = R/(gamma-1)` and `cp = gamma cv`. With no outflow, `m(t) = m0 + mdot t`. The unsteady energy balance is `m(t) cv T(t) = m0 cv T0 + mdot t cp Tin`; pressure follows from `P(t) = m(t) R T(t)/V`. Inlet enthalpy, not internal energy, accounts for flow work at the control-volume boundary.

For a target pressure at least as large as the initial pressure, the exact fill time is
`t = (Ptarget - P0) V / (mdot gamma R Tin)`.
The code evaluates this closed-form solution directly; a numerical or optimization solver is unnecessary for these assumptions. It requires positive, finite model parameters, a heat-capacity ratio greater than one, and nonnegative finite time. The target pressure must be finite and at least the initial pressure; equality gives zero duration. These checks do not establish physical feasibility.

## Where the question comes from

Topic source: R.S. Rademaker, *Assessing the thermodynamic behavior of bunkering compressed hydrogen for inland cargo vessels*, TU Delft, 2024. [Repository record](https://repository.tudelft.nl/record/uuid:b6f994c2-0d0a-4495-a69e-6642d03059cb). Thank you to the author and contributors for their research. This project is independently formulated; it does not reproduce or validate the source's model, data, figures, results, or recommendations. See [REFERENCE_AUDIT.md](REFERENCE_AUDIT.md).

Original project code copyright holder: Rajat Kumar, [ORCID 0009-0009-8115-8099](https://orcid.org/0009-0009-8115-8099). GitHub Copilot assisted with implementation, documentation and verification. The source author is credited for inspiration, not as a contributor to this project.

## Software and methods used

<details>
<summary>Show the software and versions</summary>

| Software or method | Contribution |
|---|---|
| Python 3.14.6 | Language and runtime used to run the example and independent numerical check. |
| Python standard library | `dataclasses` and `math` support the model; `unittest` runs its tests. No third-party Python packages are required. Python has its [own license](https://docs.python.org/3/license.html). |
| MATLAB 26.2.0.3386108 (R2026b) | Independent implementation and one headless, single-computational-thread cross-check; requires a separate MATLAB license. |
| GitHub Copilot desktop app 1.8.0 | AI-assisted development, documentation and verification in this session. |
| Analytical solution | The production calculation uses the closed-form mass and energy balances, not a numerical or optimization solver. A separate Python explicit-Euler integration was used as a consistency check, not as measured validation. |

</details>

## Limits

- Ideal gas with constant heat capacities; real hydrogen differs clearly at 350 bar.
- No heat reaches the vessel wall, so the real temperature rise would be smaller.
- One vessel, a constant flow, and no control or safety system.

## The other small models in this series

- [Can an offshore wind plant make hydrogen and its own water?](https://github.com/errajat060/offshore-wind-hydrogen-water)
- [How much electricity does iron from hydrogen need?](https://github.com/errajat060/hydrogen-dri-steel-balance)
- [How big must a solar and hydrogen island grid be?](https://github.com/errajat060/solar-hydrogen-microgrid-sizing)
- [Can the waste heat of an electrolyzer warm homes?](https://github.com/errajat060/electrolyzer-waste-heat-district-energy)

<!-- related -->
## Related projects

- [From which distance is liquid hydrogen cheaper on the road than compressed hydrogen?](https://github.com/errajat060/hydrogen-truck-liquid-or-gas)
- [How much does a store help a hydrogen station for forklifts?](https://github.com/errajat060/hydrogen-forklift-station-buffer)
- [Does a metal hydride tank need a heater?](https://github.com/errajat060/metal-hydride-tank-heat-transfer)
- [How long do trucks wait at a hydrogen station?](https://github.com/errajat060/hydrogen-truck-station-queue)
- [How much hydrogen fits through an old gas pipe?](https://github.com/errajat060/hydrogen-pipeline-repurposing)
- [Can waste heat compress hydrogen without moving parts?](https://github.com/errajat060/metal-hydride-compressor-screening)
- [Hydrogen for trains and buses in an Italian valley](https://github.com/errajat060/italy-h2-valley-rail-refueling-opt)
- [All my projects](https://github.com/errajat060/energy-modelling-projects)
<!-- /related -->

## Questions and thanks

- **A question or a mistake?** [Open an issue](https://github.com/errajat060/compressed-hydrogen-bunkering/issues/new) or [write to me from my website](https://errajat060.github.io/energy-modelling-projects/#write).
- **Was it useful?** A star helps other people find it. If you use a number, a figure or code, please cite it: GitHub shows "Cite this repository" on the right.

## Licence

Original project code is licensed under the [MIT License](LICENSE), copyright 2026 Rajat Kumar. This does not grant rights to the referenced source or other third-party materials.
