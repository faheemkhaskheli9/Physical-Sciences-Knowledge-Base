# Molecular graph topology descriptors

Status: draft
Tags: molecular graph; descriptor; topology; degree; cycle rank

## Concepts

For an undirected simple graph, node count V, edge count E, component count C and cycle rank E−V+C describe topology. Mean degree equals 2E/V.

## Worked example

A triangle has three vertices, three edges, one component and cycle rank one.

## Limitations and safety

Unlabeled graph topology only: cannot determine molecular identity, valence, bond order, stereochemistry or biological activity.

## Simulation

Run [simulation.py](../simulations/molecular-graph-descriptors/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/molecular-graph-descriptors/test_simulation.py) check model properties.

## Further reading

- [RDKit introductory documentation](https://rdkit.org/docs/GettingStartedInPython.html) — foundational concept; checked 2026-12-30. Original teaching model; independent review pending.
