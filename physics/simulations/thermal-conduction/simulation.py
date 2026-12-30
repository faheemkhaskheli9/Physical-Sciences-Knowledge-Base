"""Steady conductive heat transfer through a slab. Synthetic educational model."""
import csv
import sys
import math

def slab(k, area, width, left, right, x):
    if not all(map(math.isfinite, (k, area, width, left, right, x))) or min(k, area, width) <= 0 or not 0 <= x <= width:
        raise ValueError("invalid slab")
    return k*area*(left-right)/width, left+(right-left)*x/width

def rows():
    for i in range(11):
        x = i/20
        yield x, *slab(2, 1, .5, 300, 290, x)


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(["position_m","heat_rate_W","temperature_K"])
    writer.writerows(rows())
