"""Reversible adiabatic state sweep; consistent SI units."""
import math


def state(p0,v0,t0,v,gamma):
    if not all(math.isfinite(x) and x>0 for x in (p0,v0,t0,v,gamma)) or gamma<=1:
        raise ValueError("positive finite state and gamma > 1 required")
    ratio=v0/v
    p=p0*ratio**gamma
    t=t0*ratio**(gamma-1)
    work=(p0*v0-p*v)/(gamma-1)
    return p,t,work


if __name__=="__main__":
    print("volume_m3,pressure_Pa,temperature_K,work_by_gas_J")
    for i in range(11):
        v=.01*(1+i/10)
        print(v,*state(1e5,.01,300,v,1.4),sep=",")
