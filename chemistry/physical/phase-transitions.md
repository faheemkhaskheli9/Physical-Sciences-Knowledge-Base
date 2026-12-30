# Phase transitions and vapor pressure

Status: draft
Tags: vapor pressure; phase behavior; Clausius-Clapeyron

## Concepts

At liquid–vapor equilibrium the saturation pressure is temperature dependent. Approximate ln(P₂/P₁) = −ΔH_vap/R × (1/T₂ − 1/T₁), where ΔH_vap is in J/mol, temperature in K and both pressures use the same units. Positive vaporization enthalpy makes vapor pressure rise with temperature. The boiling temperature depends on the surrounding pressure, not just substance identity.

## Worked example

For a hypothetical substance with P₁ = 20 kPa at 300 K and ΔH_vap = 30 kJ/mol, the modeled vapor pressure at 310 K is approximately 29.48 kPa.

## Limitations and safety

Treat vapor as ideal and enthalpy as constant over a limited temperature range. The model is not valid close to critical points or for mixtures; never use it to design vessels, guide heating or infer safe operating limits.

## Simulation

Run [simulation.py](../simulations/phase-transitions/simulation.py) with Python 3.10+; it outputs synthetic CSV with no external dependencies. [Tests](../simulations/phase-transitions/test_simulation.py) check the key properties. Related interactive source: [Simulations/thermo.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/thermo.js). The Python model is independent of that project.

## Further reading

- [OpenStax Chemistry 2e §10.3](https://openstax.org/books/chemistry-2e/pages/10-3-phase-transitions) — foundational concept; checked 2026-12-30. Original educational model and example, not independently reviewed.
