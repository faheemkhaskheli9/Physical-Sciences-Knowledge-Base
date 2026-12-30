# Equilibrium calculations

Status: draft
Tags: equilibrium constant; mass balance; reaction quotient; ICE

## Concepts

For a hypothetical 1:1 reversible isomerization A ⇌ B in an ideal solution at fixed temperature and volume, K = a_B/a_A ≈ [B]/[A]. Conserved total concentration C = [A]+[B] and equilibrium condition Q=K give [A]=C/(1+K) and [B]=CK/(1+K). Initial-change-equilibrium tables express the same conservation and stoichiometry for more complicated reactions.

## Worked example

For C = 0.8 mol/L and K = 3, equilibrium concentrations are 0.2 mol/L A and 0.6 mol/L B. Changing starting proportions at fixed total and K does not change the predicted equilibrium.

## Limitations and safety

One ideal 1:1 reversible transformation only, no coupled reactions or activity-coefficient corrections. Equilibrium does not specify rates or experimental procedures.

## Simulation

Run [simulation.py](../simulations/equilibrium-calculations/simulation.py) with Python 3.10+; it outputs synthetic CSV with no external dependencies. [Tests](../simulations/equilibrium-calculations/test_simulation.py) check the key properties. Related interactive source: [Simulations/reactions.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/reactions.js). The Python model is independent of that project.

## Further reading

- [OpenStax Chemistry 2e §13.4](https://openstax.org/books/chemistry-2e/pages/13-4-equilibrium-calculations) — foundational concept; checked 2026-12-30. Original educational model and example, not independently reviewed.
