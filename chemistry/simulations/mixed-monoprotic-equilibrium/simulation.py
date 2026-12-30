"""Coupled ideal monoprotic equilibria: synthetic educational model."""
import csv
import math
import sys

def solve(families, w):
    families = tuple(families)
    if not math.isfinite(w) or not 1e-12 <= w <= 1:
        raise ValueError("w outside educational range")
    for c, k in families:
        if not all(map(math.isfinite, (c,k))) or not 0 <= c <= 1 or not 1e-8 <= k <= 1:
            raise ValueError("family outside educational range")
    def charged(h):
        return tuple(c*k/(k+h) for c,k in families)
    lo, hi = math.sqrt(w), math.sqrt(w)+sum(c for c,_ in families)
    for _ in range(100):
        h=(lo+hi)/2
        if h-w/h-math.fsum(charged(h)) > 0:
            hi=h
        else:
            lo=h
    h=(lo+hi)/2
    a=charged(h)
    return h, a, h-w/h-math.fsum(a)

def rows():
    families=((.1,.01),(.2,.03))
    h, a, residual=solve(families,1e-6)
    for i,((c,k),v) in enumerate(zip(families,a)):
        yield i,c,k,h,v,c-v,residual


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(['family', 'total', 'constant', 'hydrogen_coordinate', 'charged', 'uncharged', 'charge_residual'])
    writer.writerows(rows())
