# Stellar parallax and distance

Status: draft
Tags: parallax; parsec; arcseconds; uncertainty

## Concepts

For small annual parallaxes p in arcseconds, distance in parsecs is 1/p. First-order standard uncertainty is σp/p²; the inverse becomes strongly nonlinear at low signal-to-noise.

## Worked example

For synthetic p=0.1 arcsec and σp=0.005 arcsec, distance is 10 pc and linearized uncertainty is 0.5 pc.

## Limitations and safety

Positive high-signal-to-noise inputs only; no catalog inference, zero-point correction, distance prior or motion fit.

## Simulation

Run [simulation.py](../simulations/stellar-parallax/simulation.py) with Python 3.10+. The standalone standard-library model outputs synthetic CSV; [tests](../simulations/stellar-parallax/test_simulation.py) check model properties.

## Further reading

- [OpenStax Astronomy 2e §19.2](https://openstax.org/books/astronomy-2e/pages/19-2-surveying-the-stars) — foundational concept; checked 2026-12-30. Original teaching model; independent review pending.
