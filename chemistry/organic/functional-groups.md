# Functional groups and molecular graph motifs

Status: draft
Tags: functional groups; carbonyl; hydroxyl; alkene; molecular graph

## Concepts

Functional groups are structurally defined local features that help classify organic molecules. A molecular graph represents atoms as nodes and bonds as labeled edges. C=O marks a carbonyl motif, C=C an alkene-like double bond in a nonaromatic graph, and O–H a hydroxyl bond. Full functional-group classification requires additional neighbors, valence, charge and aromaticity.

## Worked example

For an explicit C–O–H graph the O–H motif count is one. A C=O graph has one carbonyl motif, but the motif alone cannot distinguish an aldehyde, ketone or other carbonyl compound.

## Limitations and safety

Only counts three explicit bond motifs; not a molecule parser or validated functional-group detector. No implicit hydrogens, resonance, aromaticity, chemical identity, hazard or reaction prediction.

## Simulation

Run [simulation.py](../simulations/functional-groups/simulation.py) with Python 3.10+; standard-library-only standalone educational CSV. [Tests](../simulations/functional-groups/test_simulation.py) check key properties. New independent educational demonstration.

## Further reading

- [OpenStax Organic Chemistry §3.1](https://openstax.org/books/organic-chemistry/pages/3-1-functional-groups) — fundamental model or concept; checked 2026-12-30. Original teaching example; independent review pending.
