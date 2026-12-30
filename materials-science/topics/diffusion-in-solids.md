# Diffusion in a periodic solid model

Status: draft
Tags: Fick second law; diffusion; periodic boundary; finite differences

## Concepts

For constant diffusivity D, Fick’s second law in one dimension is ∂C/∂t=D∂²C/∂x². A periodic discrete domain uses forward-time centered-space steps Cnewᵢ=(1−2r)Cᵢ+r(Cᵢ₋₁+Cᵢ₊₁), r=DΔt/Δx². For 0≤r≤1/2 the update preserves nonnegativity and total discrete concentration.

## Worked example

A unit pulse on a periodic grid spreads into neighboring cells; its sum stays one while the peak falls.

## Limitations and safety

Synthetic periodic mesh and constant D; no physical impurity, material coefficients, reaction, temperature or manufacturing predictions.

## Simulation

Run [simulation.py](../simulations/diffusion-in-solids/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/diffusion-in-solids/test_simulation.py) check model properties. New independent educational demonstration.

## Further reading

- [Engineering LibreTexts §20.2](https://eng.libretexts.org/Bookshelves/Materials_Science/TLP_Library_I/20%3A_Diffusion/20.02%3A_Fick%27s_Second_Law_of_Diffusion) — foundational reference; checked 2026-12-30. Original educational example; independent review pending.
