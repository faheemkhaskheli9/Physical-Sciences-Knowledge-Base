# Charged particle motion in a uniform magnetic field

Status: draft
Tags: Lorentz force; magnetic field; circular motion; gyrofrequency

## Concepts

A charge in uniform B obeys F=q v×B. With velocity initially along +x, B along +z, signed angular frequency ω=qB/m, the planar solution from the origin is x=v sin(ωt)/ω, y=v(cos(ωt)−1)/ω. Magnetic force is perpendicular to velocity, so speed is preserved; zero ω gives straight motion.

## Worked example

With synthetic q/m=1, B=1, v=1 in consistent normalized units, the particle completes a circle in 2π time units; reversing the field reverses curvature.

## Limitations and safety

Nonrelativistic single test particle, static uniform field, no electric field, collisions, radiation or apparatus design.

## Simulation

Run [simulation.py](../simulations/magnetic-particle-motion/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/magnetic-particle-motion/test_simulation.py) check model properties. Related interactive code (not necessarily the same model): [electro.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/electro.js).

## Further reading

- [OpenStax University Physics Vol. 2 §11.3](https://openstax.org/books/university-physics-volume-2/pages/11-3-motion-of-a-charged-particle-in-a-magnetic-field) — foundational reference; checked 2026-12-30. Original educational example; independent review pending.
