"""Quantum particle in an infinite well. Synthetic educational model."""
import csv
import sys
import math

def state(n, x, length=1.0):
    if not isinstance(n, int) or n < 1 or not math.isfinite(length) or length <= 0 or not 0 <= x <= length:
        raise ValueError("invalid state or coordinate")
    psi = math.sqrt(2 / length) * math.sin(n * math.pi * x / length)
    return n*n*math.pi**2/(2*length**2), psi

def rows():
    for n in (1, 2, 3):
        for i in range(21):
            x = i / 20
            energy, psi = state(n, x)
            yield n, x, energy, psi, psi**2


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(["n","x","energy","psi","probability_density"])
    writer.writerows(rows())
