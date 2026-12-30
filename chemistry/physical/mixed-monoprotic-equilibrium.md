# Coupled ideal monoprotic equilibria

Status: draft
Tags: multicomponent equilibrium; monoprotic; charge balance; bisection

## Concepts

For abstract independent monoprotic families with normalized total amounts C_i, ideal dissociation constants K_i and common positive hydrogen coordinate h, the corresponding charged fractions are K_i/(K_i+h). Charge residual is h−w/h−sum(C_i K_i/(K_i+h)); w is a positive normalized water-equilibrium parameter. Residual is strictly increasing, so a bracketed root is unique.

## Worked example

With two invented families (C=0.1, K=0.01) and (C=0.2, K=0.03), solve the residual numerically and inspect each family’s normalized distribution.

## Limitations and safety

Abstract dimensionless equilibrium problem, not a preparation recipe, real chemical mixing recommendation or measurement. No activity or ionic-strength model. Restricts synthetic parameters to a fixed finite range.

## Simulation

Run [simulation.py](../simulations/mixed-monoprotic-equilibrium/simulation.py) with Python 3.10+. Standard-library-only educational CSV; [tests](../simulations/mixed-monoprotic-equilibrium/test_simulation.py) verify model properties.

## Further reading

- [OpenStax Chemistry 2e §14.3](https://openstax.org/books/chemistry-2e/pages/14-3-relative-strengths-of-acids-and-bases) — foundational concept; checked 2026-12-30. Original teaching example; independent review pending.
