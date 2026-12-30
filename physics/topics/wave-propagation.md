# Wave propagation on a fixed string

Status: draft
Tags: wave equation; finite differences; CFL; standing wave

## Concepts

The linear string wave equation u_tt=c²u_xx supports traveling waves and standing modes. With fixed endpoints and zero initial velocity, a sine-shaped fundamental mode oscillates as sin(πx/L)cos(πct/L). A centered finite-difference update u_next=2u−u_prev+r²(u_left−2u+u_right) uses r=cΔt/Δx; require r≤1 in this ideal 1D scheme.

## Worked example

For L=1 m, c=1 m/s, at time 0.5 s the displacement is approximately zero everywhere; at 1 s it is inverted.

## Limitations and safety

Uniform linear lossless string, fixed ends, fundamental initial mode, finite mesh. Numerical dispersion and finite-step error remain. No real acoustic or structural predictions.

## Simulation

Run [simulation.py](../simulations/wave-propagation/simulation.py) with Python 3.10+; standalone, standard-library-only synthetic CSV. [Tests](../simulations/wave-propagation/test_simulation.py) check model properties. Related existing simulator source (not necessarily the same model): [waves.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/waves.js).

## Further reading

- [OpenStax University Physics §16.2](https://openstax.org/books/university-physics-volume-1/pages/16-2-mathematics-of-waves) — foundational reference; checked 2026-12-30. Original teaching model; independent review pending.
