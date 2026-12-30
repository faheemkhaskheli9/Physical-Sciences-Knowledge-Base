# Ideal gases and pressure-volume relationships

Status: draft
Tags: ideal gases; numerical model; simulation

## Concepts

For an ideal gas, PV = nRT, with pressure in Pa, volume in m³, amount in mol and absolute temperature in K. At fixed n,T, pressure varies inversely with volume (Boyle); at fixed n,P, volume scales with absolute temperature (Charles). The ideal model neglects molecular volume and attractions.

## Worked example

One mole at 300 K in 0.025 m³ has pressure about 99.8 kPa. Doubling volume at the same temperature halves pressure.

## Limitations and safety

Not accurate near condensation or at high density. Do not use for vessel design, hazardous gases or laboratory operations; use validated equations of state and qualified review.

## Simulation

Run the [standalone Python model](../simulations/ideal-gases/simulation.py) from any directory; it writes CSV to stdout and requires only Python 3.10+. See [tests](../simulations/ideal-gases/test_simulation.py). The existing [Simulations thermo module](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/thermo.js) offers a related interactive experiment; the local script does not depend on it. Change parameters in the script to compare hypotheses; results are synthetic, not measurements.

## Further reading

- [OpenStax textbook section](https://openstax.org/books/chemistry-2e/pages/9-summary) — supports the conceptual model and assumptions; checked 2026-12-30.
