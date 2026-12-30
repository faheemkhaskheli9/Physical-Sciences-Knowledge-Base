# Reversible adiabatic ideal-gas process

Status: draft
Tags: thermodynamics; adiabatic; pressure volume; first law

## Concepts

For a reversible adiabatic ideal gas with constant γ=Cp/Cv>1, pV^γ is constant, and TV^(γ−1) is constant. With work by the gas positive, W=(p₁V₁−p₂V₂)/(γ−1) and ΔU=−W. Adiabatic alone does not imply these equations for irreversible changes.

## Worked example

For a modeled volume doubling with γ=1.4, p₂/p₁=2⁻¹·⁴≈0.379 and T₂/T₁=2⁻⁰·⁴≈0.758.

## Limitations and safety

Equilibrium endpoints in ideal reversible model; no heat capacity variation, irreversible flow, combustion, machine or pressure vessel design.

## Simulation

Run [simulation.py](../simulations/adiabatic-processes/simulation.py) with Python 3.10+; standard-library-only standalone educational CSV. [Tests](../simulations/adiabatic-processes/test_simulation.py) check key properties. Related interactive source (not necessarily the identical model): [thermo.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/thermo.js).

## Further reading

- [OpenStax University Physics Vol. 2 Ch. 3](https://openstax.org/books/university-physics-volume-2/pages/3-summary) — fundamental model or concept; checked 2026-12-30. Original teaching example; independent review pending.
