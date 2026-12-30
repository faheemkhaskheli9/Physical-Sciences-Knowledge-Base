# Main-sequence stellar luminosity and lifetime

Status: draft
Tags: stellar evolution; mass luminosity; main sequence; lifetime

## Concepts

Hydrogen-burning main-sequence stars broadly show a mass–luminosity trend. An illustrative approximation is L/L☉≈(M/M☉)^3.9. If available fuel roughly scales with mass, lifetime scales as mass/luminosity, so the approximation gives t≈10¹⁰ years × (M/M☉)^−2.9. Later stages depend on mass and structure rather than this simple formula.

## Worked example

One solar mass gives one solar luminosity and 10 billion years by construction. Two solar masses give roughly 14.9 solar luminosities and 1.34 billion years in this approximation.

## Limitations and safety

Simple scaling near solar masses (0.5–3 supported); exponent, fuel fraction and lifetime vary with mass, composition and evolution. Not a stellar evolution solver or observational fit.

## Simulation

Run [simulation.py](../simulations/stellar-main-sequence/simulation.py) with Python 3.10+; standard-library-only standalone educational CSV. [Tests](../simulations/stellar-main-sequence/test_simulation.py) check key properties. Related interactive source (not necessarily the identical model): [stars.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/stars.js).

## Further reading

- [OpenStax Astronomy 2e §18.2](https://openstax.org/books/astronomy-2e/pages/18-2-measuring-stellar-masses) — fundamental model or concept; checked 2026-12-30. Original teaching example; independent review pending.
- [OpenStax Astronomy 2e Ch. 22 exercise 34](https://openstax.org/books/astronomy-2e/pages/22-figuring-for-yourself) — lifetime scaling.
