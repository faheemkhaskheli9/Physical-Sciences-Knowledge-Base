"""Signed tetrahedral volume with four ordered distinguishable vertices."""
import math


def signed_volume(points):
    points = tuple(tuple(p) for p in points)
    if len(points) != 4 or any(len(p) != 3 for p in points) or not all(math.isfinite(v) for p in points for v in p):
        raise ValueError("four finite 3D points required")
    a, b, c = (tuple(x-y for x,y in zip(p, points[3])) for p in points[:3])
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0]))/6


if __name__ == "__main__":
    p = [(1,0,0),(0,1,0),(0,0,1),(0,0,0)]
    print("configuration,signed_volume")
    print("original", signed_volume(p), sep=",")
    print("mirror", signed_volume([(-x,y,z) for x,y,z in p]), sep=",")
