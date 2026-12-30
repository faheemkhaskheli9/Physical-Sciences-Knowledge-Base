# Hydrostatic isothermal atmosphere

Status: draft
Tags: hydrostatic pressure; scale height; ideal gas; atmosphere

## Concepts

Hydrostatic balance dp/dz=−ρg and the ideal dry-gas equation p=ρ R_specific T yield p(z)=p₀ exp(−z/H) for constant g and T, where scale height H=R_specific T/g. Density follows ρ=p/(R_specific T).

## Worked example

With illustrative dry-air R_specific=287 J/(kg K), constant T=288 K and g=9.81 m/s², H≈8.43 km. At one scale height, pressure is p₀/e.

## Limitations and safety

Constant temperature, gravity and composition; no weather, moisture, altitude-dependent temperature, upper-atmosphere physics, aeronautics or forecasts.

## Simulation

Run [simulation.py](../simulations/isothermal-atmosphere/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/isothermal-atmosphere/test_simulation.py) check model properties. Related interactive code (not necessarily the same model): [weather.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/weather.js).

## Further reading

- [OpenStax University Physics Vol. 1 §14.1](https://openstax.org/books/university-physics-volume-1/pages/14-1-fluids-density-and-pressure) — foundational reference; checked 2026-12-30. Original educational example; independent review pending.
