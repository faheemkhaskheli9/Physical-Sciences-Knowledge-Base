# Ideal dilute lattice vacancy equilibrium

Status: draft
Tags: crystal defects; vacancies; Boltzmann factor; lattice

## Concepts

Ignoring formation entropy and vacancy interactions, the dilute equilibrium vacancy fraction is approximated by exp(−E_f/(k_B T)). Express the dimensionless ratio as x=E_f/(k_B T).

## Worked example

At x=10 the approximation gives about 0.0000454.

## Limitations and safety

Restricted to dimensionless x≥5 to emphasize dilute conditions; no material-specific calibration, diffusion kinetics or processing recommendation.

## Simulation

Run [simulation.py](../simulations/vacancy-equilibrium/simulation.py) with Python 3.10+. The standalone standard-library model outputs synthetic CSV; [tests](../simulations/vacancy-equilibrium/test_simulation.py) check model properties.

## Further reading

- [IIT Kanpur — defect structure and mechanical behaviour](https://home.iitk.ac.in/~anandh/MSE694/Defect_structure_and_Mechanical_Behaviour_of_nanomaterials.pdf#page=3) — foundational concept; checked 2026-12-30. Original teaching model; independent review pending.
