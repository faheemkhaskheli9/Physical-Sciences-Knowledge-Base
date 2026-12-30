"""Stellar parallax and distance: synthetic educational model."""
import csv
import math
import sys

def distance(p, sigma):
    if not all(map(math.isfinite, (p, sigma))) or p <= 0 or not 0 <= sigma <= .1*p:
        raise ValueError("positive parallax and small relative uncertainty required")
    return 1/p, (sigma/p)/p

def rows():
    for p in (.01, .02, .1, .2, 1):
        yield p, .05*p, *distance(p, .05*p)


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(['parallax_arcsec', 'sigma_arcsec', 'distance_pc', 'linearized_sigma_pc'])
    writer.writerows(rows())
