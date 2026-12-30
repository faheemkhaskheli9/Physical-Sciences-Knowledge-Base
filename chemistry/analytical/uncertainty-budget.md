# Independent measurement uncertainty budget

Status: draft
Tags: uncertainty budget; Type A; Type B; sensitivity coefficient; standard uncertainty

## Concepts

For independent inputs with standard uncertainties u_i and linear sensitivities c_i, output standard uncertainty is sqrt(sum((c_i u_i)²)). Type A and B describe evaluation methods rather than physical error classes. A symmetric rectangular half-width a corresponds to u=a/sqrt(3).

## Worked example

A synthetic repeatability uncertainty 0.3 and rectangular half-width 0.4√3 with unit sensitivities give combined u=0.5.

## Limitations and safety

Linear independent components only; no correlations, calibration data, coverage factor, degrees of freedom or completeness guarantee.

## Simulation

Run [simulation.py](../simulations/uncertainty-budget/simulation.py) with Python 3.10+. The standalone standard-library model outputs synthetic CSV; [tests](../simulations/uncertainty-budget/test_simulation.py) check model properties.

## Further reading

- [NIST Engineering Statistics Handbook — uncertainty budgets and sensitivity coefficients](https://www.itl.nist.gov/div898/handbook/mpc/section5/mpc56.htm) — foundational concept; checked 2026-12-30. Original teaching model; independent review pending.
