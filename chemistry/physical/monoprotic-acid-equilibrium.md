# Monoprotic acid equilibrium and charge balance

Status: draft
Tags: acid equilibrium; charge balance; hydronium; Ka; water autoionization

## Concepts

For a hypothetical monoprotic acid in an ideal aqueous solution, total concentration C=[HA]+[A⁻], Ka≈h[A⁻]/[HA], and Kw≈h[OH⁻]. Electroneutrality gives h=C Ka/(Ka+h)+Kw/h. The residual h−C Ka/(Ka+h)−Kw/h increases monotonically for h>0, so bisection determines a unique positive root. Use concentration as an approximation to activity.

## Worked example

For zero analytical acid concentration at 25°C with Kw=10⁻¹⁴, h=10⁻⁷ mol/L. With illustrative C=0.01 mol/L and Ka=10⁻⁵ (concentration approximation), h≈3.11×10⁻⁴ mol/L.

## Limitations and safety

Ideal solution, fixed Kw at 25°C, no salts, multiple ionizations or activity corrections; finite supported input range C≤1 and 10⁻¹⁴≤Ka≤1. Synthetic calculations only; no laboratory preparation, dosing or handling guidance.

## Simulation

Run [simulation.py](../simulations/monoprotic-acid-equilibrium/simulation.py) with Python 3.10+; standard-library-only standalone educational CSV. [Tests](../simulations/monoprotic-acid-equilibrium/test_simulation.py) check key properties. New independent educational demonstration.

## Further reading

- [OpenStax Chemistry 2e §14.3](https://openstax.org/books/chemistry-2e/pages/14-3-relative-strengths-of-acids-and-bases) — fundamental model or concept; checked 2026-12-30. Original teaching example; independent review pending.
