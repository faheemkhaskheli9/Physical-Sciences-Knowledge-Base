# Planetary radiative energy balance

Status: draft
Tags: climate; albedo; Stefan-Boltzmann; radiative equilibrium

## Concepts

A spherical planet receives projected solar flux over a disk and radiates over its surface, so global mean absorbed solar flux is S(1−α)/4. For a uniform effective blackbody emission temperature T_eff, outgoing flux σT_eff⁴ balances absorbed flux. This defines effective radiating temperature, not surface temperature.

## Worked example

For illustrative S=1361 W/m² and α=0.3, the model gives absorbed flux ≈238 W/m² and T_eff≈255 K.

## Limitations and safety

Zero-dimensional, uniform radiating temperature; excludes atmosphere vertical structure, greenhouse feedbacks, oceans, clouds, spatial and seasonal dynamics. Not a climate forecast.

## Simulation

Run [simulation.py](../simulations/planetary-energy-balance/simulation.py) with Python 3.10+; standard-library-only standalone educational CSV. [Tests](../simulations/planetary-energy-balance/test_simulation.py) check key properties. Related interactive source (not necessarily the identical model): [climate.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/climate.js).

## Further reading

- [NASA Earth Observatory — Climate and Earth’s Energy Budget](https://science.nasa.gov/earth/earth-observatory/climate-and-earths-energy-budget/) — fundamental model or concept; checked 2026-12-30. Original teaching example; independent review pending.
