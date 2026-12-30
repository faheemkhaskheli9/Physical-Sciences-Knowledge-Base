"""Ideal fluid continuity and Bernoulli balance. Synthetic educational model."""
import csv
import sys
import math

def section(area, flow, density, total_pressure):
    if not all(map(math.isfinite, (area, flow, density, total_pressure))) or min(area, density) <= 0 or flow < 0:
        raise ValueError("invalid ideal flow")
    velocity = flow/area
    return velocity, total_pressure-density*velocity**2/2

def rows():
    for area in (1, 1.5, 2, 3, 4):
        yield area, *section(area, 2, 1, 10)


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(["normalized_area","velocity","static_pressure"])
    writer.writerows(rows())
