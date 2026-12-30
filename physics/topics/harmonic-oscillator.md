# Simple harmonic motion

Status: draft
Tags: harmonic oscillator; numerical model; simulation

## Concepts

For an ideal mass on a linear spring, F = -kx. The equation m x'' = -kx gives angular frequency ω = √(k/m), period 2π/ω and displacement A cos(ωt) for release from rest. Total energy is ½mv² + ½kx².

## Worked example

With mass 1 kg, stiffness 4 N/m and amplitude 0.5 m, the period is π seconds and the total energy is 0.5 J.

## Limitations and safety

Assumes a linear spring, no damping, and an inertial frame. It does not model large deformation or real equipment.

## Simulation

Run the [standalone Python model](../simulations/harmonic-oscillator/simulation.py) from any directory; it writes CSV to stdout and requires only Python 3.10+. See [tests](../simulations/harmonic-oscillator/test_simulation.py). The existing [Simulations mechanics module](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/mechanics.js) offers a related interactive experiment; the local script does not depend on it. Change parameters in the script to compare hypotheses; results are synthetic, not measurements.

## Further reading

- [OpenStax textbook section](https://openstax.org/books/university-physics-volume-1/pages/15-1-simple-harmonic-motion) — supports the conceptual model and assumptions; checked 2026-12-30.
