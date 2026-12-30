# Keplerian elliptical orbits

Status: draft
Tags: Kepler laws; mean anomaly; eccentric anomaly; ellipse; orbital period

## Concepts

In an ideal two-body bound orbit the separation follows an ellipse. The mean anomaly M advances uniformly as 2πt/P; Kepler’s equation M=E−e sin E gives eccentric anomaly E for eccentricity 0≤e<1. Coordinates relative to a focus are x=a(cos E−e), y=a√(1−e²)sin E. This parameterization implements equal swept area in equal time; P=2π√(a³/μ).

## Worked example

For a=1 and e=0.5 in normalized distance units, periapsis is 0.5 and apoapsis 1.5. At e=0, the orbit is circular.

## Limitations and safety

Ideal Newtonian ellipse, no perturbations, inclination or relativity. Illustrative normalized units, not ephemerides or precision navigation.

## Simulation

Run [simulation.py](../simulations/keplerian-orbits/simulation.py) with Python 3.10+; standard-library-only standalone educational CSV. [Tests](../simulations/keplerian-orbits/test_simulation.py) check key properties. Related interactive source (not necessarily the identical model): [gravity.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/gravity.js).

## Further reading

- [OpenStax Astronomy 2e §3.1](https://openstax.org/books/astronomy-2e/pages/3-1-the-laws-of-planetary-motion) — fundamental model or concept; checked 2026-12-30. Original teaching example; independent review pending.
