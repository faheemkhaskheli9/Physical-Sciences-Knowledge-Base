"""Ideal monoatomic cubic hard-sphere packing."""
import math

GEOMETRIES={"SC":(1,2),"BCC":(2,4/math.sqrt(3)),"FCC":(4,2*math.sqrt(2))}


def cell(kind,radius):
    if kind not in GEOMETRIES or not math.isfinite(radius) or radius<=0:
        raise ValueError("known lattice and positive finite radius required")
    n,ratio=GEOMETRIES[kind]
    side=ratio*radius
    if not math.isfinite(side):
        raise ValueError("cell side outside numerical range")
    return n,side,n*4*math.pi/(3*ratio**3)


if __name__=="__main__":
    print("lattice,atoms,side_nm,packing_fraction")
    for kind in GEOMETRIES:
        print(kind,*cell(kind,.1),sep=",")
