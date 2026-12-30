"""Ideal synthetic diprotic speciation at fixed Kw."""
import math

KW=1e-14


def fractions(h,k1,k2):
    weights=(h*h,k1*h,k1*k2)
    total=sum(weights)
    return tuple(w/total for w in weights)


def equilibrium(c,k1,k2):
    if not all(map(math.isfinite,(c,k1,k2))) or not 0<=c<=1 or not 1e-14<=k2<=k1<=1:
        raise ValueError("unsupported illustrative C or stepwise constants")
    lo,hi=KW**.5,2*c+KW**.5
    for _ in range(90):
        h=(lo+hi)/2
        _,a,b=fractions(h,k1,k2)
        if h-c*(a+2*b)-KW/h>0:
            hi=h
        else:
            lo=h
    h=(lo+hi)/2
    return h,*(c*a for a in fractions(h,k1,k2)),KW/h


if __name__=="__main__":
    print("C,H3O,H2A,HA,A,OH")
    for c in (0,1e-7,1e-5,.001,.01):
        print(c,*equilibrium(c,1e-4,1e-7),sep=",")
