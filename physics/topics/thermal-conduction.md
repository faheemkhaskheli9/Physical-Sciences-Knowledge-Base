# Steady conductive heat transfer through a slab

Status: draft
Tags: heat transfer; Fourier law; thermal conductivity; temperature gradient

## Concepts

A homogeneous plane slab in steady one-dimensional conduction with constant conductivity has heat rate q=kA(T_left−T_right)/d and a linear temperature profile.

## Worked example

For synthetic k=2 W/(m K), area 1 m², thickness 0.5 m and difference 10 K, heat rate is 40 W.

## Limitations and safety

Ideal steady conduction only; no contact resistance, convection, phase change or temperature-dependent properties. Not equipment design.

## Simulation

Run [simulation.py](../simulations/thermal-conduction/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/thermal-conduction/test_simulation.py) check model properties. Related interactive source (not the identical model): [thermo.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/thermo.js).

## Further reading

- [OpenStax University Physics Vol. 2 Ch. 1](https://openstax.org/books/university-physics-volume-2/pages/1-summary) — foundational concept; checked 2026-12-30. Original teaching model; independent review pending.
