# Momentum and one-dimensional collisions

Status: draft
Tags: momentum; conservation; restitution; kinetic energy

## Concepts

For two isolated masses in a 1D collision, momentum m₁u₁+m₂u₂ is conserved. The coefficient of restitution e∈[0,1] specifies post-collision relative speed v₂−v₁=e(u₁−u₂). Expressing velocities relative to center-of-mass velocity gives an analytic update. Kinetic energy is conserved for e=1 and reduced for e<1.

## Worked example

Equal masses, u₁=2 m/s and u₂=0, exchange velocities when e=1. For e=0 both leave with 1 m/s.

## Limitations and safety

Point-body isolated instant collision; requires approaching bodies in the assumed ordering. Does not model contact forces, deformation, rotations or real impacts.

## Simulation

Run [simulation.py](../simulations/momentum-collisions/simulation.py) with Python 3.10+; standalone, standard-library-only synthetic CSV. [Tests](../simulations/momentum-collisions/test_simulation.py) check model properties. Related existing simulator source (not necessarily the same model): [mechanics.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/mechanics.js).

## Further reading

- [OpenStax University Physics §9.4](https://openstax.org/books/university-physics-volume-1/pages/9-4-types-of-collisions) — foundational reference; checked 2026-12-30. Original teaching model; independent review pending.
