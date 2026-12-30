# Coupled diprotic acid equilibria

Status: draft
Tags: polyprotic; coupled equilibrium; speciation; electroneutrality

## Concepts

For an ideal hypothetical diprotic acid H₂A with stepwise constants K₁,K₂, at hydronium concentration h the species fractions are h²/D, K₁h/D, K₁K₂/D, with D=h²+K₁h+K₁K₂. Mass balance and electroneutrality require h=C(α₁+2α₂)+Kw/h. The residual is increasing, enabling bisection.

## Worked example

At C=0, water-only h=√Kw. At positive C the calculated species sum to C and the charge balance closes.

## Limitations and safety

Ideal fixed-temperature concentration model with illustrative constants only. No salts, activity corrections, actual substance predictions or laboratory procedures.

## Simulation

Run [simulation.py](../simulations/diprotic-equilibrium/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/diprotic-equilibrium/test_simulation.py) check model properties. New independent educational demonstration.

## Further reading

- [OpenStax Chemistry 2e Ch. 14](https://openstax.org/books/chemistry-2e/pages/14-summary) — foundational reference; checked 2026-12-30. Original educational example; independent review pending.
