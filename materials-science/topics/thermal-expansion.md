# Linear thermal expansion of solids

Status: draft
Tags: thermal expansion; coefficient; temperature; free expansion

## Concepts

For an unconstrained homogeneous solid over a modest temperature interval with approximately constant linear coefficient α, ΔL=αL₀ΔT. An isotropic solid expands equally along three axes; first-order volume strain is 3αΔT.

## Worked example

For synthetic L₀=2 m, α=10⁻⁵ K⁻¹ and ΔT=50 K, ΔL=0.001 m.

## Limitations and safety

Small-strain free expansion only; no real material properties, restraint stress, phase change or component design. The strain limit is numerical scope, not a safety threshold.

## Simulation

Run [simulation.py](../simulations/thermal-expansion/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/thermal-expansion/test_simulation.py) check model properties. New independent educational demonstration.

## Further reading

- [OpenStax University Physics Vol. 2 §1.3](https://openstax.org/books/university-physics-volume-2/pages/1-3-thermal-expansion) — foundational reference; checked 2026-12-30. Original educational example; independent review pending.
