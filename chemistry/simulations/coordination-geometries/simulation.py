"""Enumerate labeled octahedral ML4X2 placements."""
from itertools import combinations

SITES = ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))


def arrangements():
    for i,j in combinations(range(6),2):
        dot = sum(a*b for a,b in zip(SITES[i], SITES[j]))
        yield i, j, "trans" if dot == -1 else "cis"


if __name__ == "__main__":
    print("site_a,site_b,class")
    for row in arrangements():
        print(*row, sep=",")
