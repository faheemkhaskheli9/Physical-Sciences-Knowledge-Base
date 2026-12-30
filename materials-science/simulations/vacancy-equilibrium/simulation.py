"""Ideal dilute lattice vacancy equilibrium: synthetic educational model."""
import csv
import math
import sys

def vacancy_fraction(ratio):
    if not math.isfinite(ratio) or ratio < 5:
        raise ValueError("dilute-model ratio must be at least five")
    return math.exp(-ratio)

def rows():
    for ratio in (5,7,10,15,20):
        yield ratio,vacancy_fraction(ratio)


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(['formation_energy_over_kT', 'vacancy_fraction'])
    writer.writerows(rows())
