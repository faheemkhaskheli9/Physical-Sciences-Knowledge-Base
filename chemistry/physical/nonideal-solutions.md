# Nonideal binary solutions

Status: draft
Tags: activity coefficient; Margules; Raoult law

## Concepts

A liquid activity is aᵢ=γᵢxᵢ for a pure-liquid reference state. For a symmetric one-parameter Margules model, ln γ₁=A x₂² and ln γ₂=A x₁². Assuming an ideal vapor and negligible pressure correction, pᵢ=xᵢγᵢPᵢ*, with total pressure p₁+p₂. A=0 gives ideal Raoult behavior.

## Worked example

For hypothetical pure vapor pressures 20 and 10 kPa, x₁=0.5 and A=0.8, both activity coefficients are exp(0.2), and total pressure is about 18.32 kPa.

## Limitations and safety

Only a synthetic homogeneous binary system; A limited to [−1,1] to avoid modeling phase separation. No real mixture predictions, operating conditions or vessel design.

## Simulation

Run [simulation.py](../simulations/nonideal-solutions/simulation.py) with Python 3.10+; standalone, standard-library-only synthetic CSV. [Tests](../simulations/nonideal-solutions/test_simulation.py) check model properties. Related existing simulator source (not necessarily the same model): [thermo.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/thermo.js).

## Further reading

- [Chemistry LibreTexts §24.9](https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Physical_Chemistry_%28LibreTexts%29/24%3A_Solutions_I_-_Volatile_Solutes/24.09%3A_Gibbs_Energy_of_Mixing_of_Binary_Solutions_in_Terms_of_the_Activity_Coefficient) — foundational reference; checked 2026-12-30. Original teaching model; independent review pending.
