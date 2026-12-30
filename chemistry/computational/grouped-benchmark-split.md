# Grouped molecular benchmark splits

Status: draft
Tags: benchmark split; leakage; grouped validation; reproducibility

## Concepts

Grouping related records before a seeded split prevents a supplied group from appearing in both partitions. Group choice and external validation matter; random row splitting can overstate generalization.

## Worked example

Four synthetic groups split into three training groups and one test group.

## Limitations and safety

Synthetic IDs only; group isolation is not proof of chemical independence. No actual scaffold extraction, stratification or benchmark performance claims.

## Simulation

Run [simulation.py](../simulations/grouped-benchmark-split/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/grouped-benchmark-split/test_simulation.py) check model properties.

## Further reading

- [scikit-learn GroupShuffleSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupShuffleSplit.html) — foundational concept; checked 2026-12-30. Original teaching model; independent review pending.
