# Newtonian gravity and orbital dynamics

Status: draft
Tags: gravity; velocity Verlet; circular orbit; conservation

## Concepts

For a negligible test mass orbiting a fixed spherical source, acceleration is −μr/|r|³ with μ=GM, and specific mechanical energy is v²/2−μ/|r|. A circular orbit has speed √(μ/r). Velocity Verlet advances positions using acceleration, then updates velocities using the average of old and new acceleration. Its energy error is usually bounded for sufficiently resolved regular orbits, not identically zero.

## Worked example

In normalized units μ=1 and r=1, circular speed is 1, specific energy −0.5 and orbital period 2π time units.

## Limitations and safety

Point mass, 2D test particle, Newtonian gravity, no perturbations or collisions. Finite timestep gives numerical error; singular close approaches require special treatment. Not navigation or mission planning software.

## Simulation

Run [simulation.py](../simulations/newtonian-orbits/simulation.py) with Python 3.10+; it outputs synthetic CSV with no external dependencies. [Tests](../simulations/newtonian-orbits/test_simulation.py) check the key properties. Related interactive source: [Simulations/gravity.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/gravity.js). The Python model is independent of that project.

## Further reading

- [OpenStax University Physics Vol. 1, Ch. 13 equations](https://openstax.org/books/university-physics-volume-1/pages/13-key-equations) — foundational concept; checked 2026-12-30. Original educational model and example, not independently reviewed.
