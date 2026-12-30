# Propagation of correlated standard uncertainty

Status: draft
Tags: uncertainty propagation; covariance; sensitivity coefficients; combined uncertainty

## Concepts

For y=aX+bY with fixed sensitivities a,b and input standard uncertainties uX,uY, variance is a²uX²+b²uY²+2abρuXuY. This is exact for linear combinations and a first-order approximation for nonlinear models when sensitivities are local derivatives. Correlations can increase or decrease uncertainty.

## Worked example

For a=b=1, uX=3, uY=4 and ρ=0, combined standard uncertainty is 5. At ρ=1 it is 7 and at ρ=−1 it is 1.

## Limitations and safety

The input uncertainties and correlation must be justified. No coverage factor, nonlinear validation, systematic-error audit or complete uncertainty budget.

## Simulation

Run [simulation.py](../simulations/combined-uncertainty/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/combined-uncertainty/test_simulation.py) check model properties. New independent educational demonstration.

## Further reading

- [NIST — Combining uncertainty components](https://physics.nist.gov/cuu/Uncertainty/combination.html) — foundational reference; checked 2026-12-30. Original educational example; independent review pending.
