# Molecular data and modeling

Status: draft (not independently reviewed)  
Tags: SMILES InChI PubChem NIST molecular descriptors quantum chemistry molecular dynamics uncertainty

## Concepts

A molecular formula encodes composition, while structural identifiers represent more detailed connectivity and sometimes stereochemistry. Record the exact structure, charge, protonation, tautomer and source before combining datasets. Descriptors summarize molecular properties; fingerprints encode selected structural patterns. Quantum methods and molecular dynamics answer different questions with method-dependent approximations. Validate predictions against relevant measurements and include uncertainty.

## Worked example

Two records with identical formulas may be distinct isomers. Deduplicate with explicit structure identity plus a documented stereochemistry and salt policy rather than a formula-only key.

## Limitations and safety

Split ML evaluation by scaffold, time or source when appropriate; avoid near-duplicate leakage. A predicted property is not experimentally measured evidence.

## Further reading

- https://webbook.nist.gov/ — authoritative reference entry point; consult the relevant definition or data record.
- [Knowledge base index](../INDEX.md)
