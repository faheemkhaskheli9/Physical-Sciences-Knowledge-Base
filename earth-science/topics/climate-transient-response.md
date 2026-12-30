# Linear climate energy-balance response

Status: draft
Tags: climate dynamics; forcing; heat capacity; feedback; response time

## Concepts

A one-box anomaly model C dT/dt=F−λT with constant forcing and positive restoring coefficient has equilibrium F/λ and time constant C/λ. From zero, T=(F/λ)(1−exp(−tλ/C)).

## Worked example

In normalized units, F=2, λ=1, C=4 yields equilibrium 2 and response ≈1.264 at t=4.

## Limitations and safety

Synthetic normalized coefficients, not a calibrated Earth prediction; no geographic effects, feedback variation or coupled ocean dynamics.

## Simulation

Run [simulation.py](../simulations/climate-transient-response/simulation.py) with Python 3.10+. The standalone standard-library model outputs synthetic CSV; [tests](../simulations/climate-transient-response/test_simulation.py) check model properties.

## Further reading

- [NASA CERES science team — linear global temperature model](https://ceres.larc.nasa.gov/documents/STM/2012-10/Wed_03_ceres_IH.pdf#page=2) — foundational concept; checked 2026-12-30. Original teaching model; independent review pending.
