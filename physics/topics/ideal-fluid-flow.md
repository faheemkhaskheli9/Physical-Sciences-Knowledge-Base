# Ideal fluid continuity and Bernoulli balance

Status: draft
Tags: fluid dynamics; mass conservation; continuity; Bernoulli pressure

## Concepts

For steady incompressible flow, A₁v₁=A₂v₂. Along an ideal streamline at equal elevation, p+ρv²/2 is constant.

## Worked example

With normalized density 1, flow rate 2 and areas 2 and 1, velocities are 1 and 2; static pressure drops by 1.5 normalized units.

## Limitations and safety

Inviscid, incompressible, steady streamline only; ignores losses and cavitation. Not equipment or pressure-system design.

## Simulation

Run [simulation.py](../simulations/ideal-fluid-flow/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/ideal-fluid-flow/test_simulation.py) check model properties. Related interactive source (not the identical model): [fluids.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/fluids.js).

## Further reading

- [OpenStax University Physics Vol. 1 §14.6](https://openstax.org/books/university-physics-volume-1/pages/14-6-bernoullis-equation) — foundational concept; checked 2026-12-30. Original teaching model; independent review pending.
