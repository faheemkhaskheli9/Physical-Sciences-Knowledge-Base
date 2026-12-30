# Reduced Lennard-Jones pair potential

Status: draft
Tags: molecular mechanics; reduced units; potential energy; force

## Concepts

In reduced units r/σ=x and U/ε=4(x⁻¹²−x⁻⁶). The dimensionless radial force is −d(U/ε)/dx=24(2x⁻¹²−x⁻⁶)/x. The minimum is at x=2^(1/6) with U/ε=−1.

## Worked example

At x=1 the energy is zero and the radial force is positive (repulsive).

## Limitations and safety

Generic pair potential with no substance-specific parameters, many-body effects, electrostatics, dynamics or validated force field. Restricts the reduced distance to a finite illustrative interval.

## Simulation

Run [simulation.py](../simulations/lennard-jones-potential/simulation.py) with Python 3.10+. Standard-library-only educational CSV; [tests](../simulations/lennard-jones-potential/test_simulation.py) verify model properties.

## Further reading

- [Chemistry LibreTexts — intermolecular forces](https://chem.libretexts.org/Courses/Western_Washington_University/Biophysical_Chemistry_%28Smirnov_and_McCarty%29/03%3A_Molecular_Mechanics_and_Statistical_Thermodynamics/3.02%3A_Intermolecular_Forces) — foundational concept; checked 2026-12-30. Original teaching example; independent review pending.
