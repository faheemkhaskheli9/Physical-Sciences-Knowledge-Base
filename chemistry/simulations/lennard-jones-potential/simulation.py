"""Reduced Lennard-Jones pair potential: synthetic educational model."""
import csv
import math
import sys

def pair(x):
    if not math.isfinite(x) or not .5 <= x <= 100:
        raise ValueError("distance outside educational range")
    z=x**-6
    return 4*(z*z-z),24*(2*z*z-z)/x

def rows():
    for i in range(51):
        x=.8+i*.04
        yield x,*pair(x)


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(['reduced_distance', 'reduced_energy', 'reduced_radial_force'])
    writer.writerows(rows())
