# Repeatability and standard uncertainty

Status: draft
Tags: Type A; standard error; precision; measurement uncertainty; Monte Carlo

## Concepts

For independent replicate observations under unchanged conditions, estimate the mean with x̄, sample standard deviation s using n−1 degrees of freedom, and standard uncertainty of the mean u_A=s/√n. Precision is not accuracy: a consistent offset is not removed by replication. Other components (calibration, resolution and systematic effects) require separate assessment, including correlations where relevant.

## Worked example

Synthetic measurements 9.9, 10.0 and 10.1 in the same units yield mean 10.0, sample standard deviation 0.1, and standard uncertainty of the mean about 0.0577.

## Limitations and safety

Assumes independent repeatability observations. The estimator is not a complete uncertainty budget, confidence interval, calibration certificate or acceptance criterion. Simulation uses generated Gaussian values, not real measurements.

## Simulation

Run [simulation.py](../simulations/measurement-uncertainty/simulation.py) with Python 3.10+; it outputs synthetic CSV with no external dependencies. [Tests](../simulations/measurement-uncertainty/test_simulation.py) check the key properties. This is an independent standalone model.

## Further reading

- [NIST Type A uncertainty evaluation](https://physics.nist.gov/cuu/Uncertainty/typea.html) — foundational concept; checked 2026-12-30. Original educational model and example, not independently reviewed.
