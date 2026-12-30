"""Symmetric Margules liquid + ideal vapor, synthetic pressure sweep."""
import math


def partial_pressures(x, p1, p2, a):
    if not all(map(math.isfinite, (x, p1, p2, a))) or not 0 <= x <= 1 or min(p1, p2) <= 0 or abs(a) > 1:
        raise ValueError("finite composition in [0,1], positive pressures, |A| <= 1")
    return x*math.exp(a*(1-x)**2)*p1, (1-x)*math.exp(a*x*x)*p2


if __name__ == "__main__":
    print("x1,p1_Pa,p2_Pa,total_Pa")
    for i in range(21):
        x = i/20
        p, q = partial_pressures(x, 20000, 10000, .8)
        print(x, p, q, p+q, sep=",")
