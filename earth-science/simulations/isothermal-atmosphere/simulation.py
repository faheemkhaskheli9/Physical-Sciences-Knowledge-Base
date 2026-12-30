"""Idealized isothermal atmosphere pressure/density profile."""
import math


def profile(p0,temperature,g,gas_constant,height):
    if not all(map(math.isfinite,(p0,temperature,g,gas_constant,height))) or min(p0,temperature,g,gas_constant)<=0 or height<0:
        raise ValueError("positive finite reference parameters and nonnegative altitude")
    h=gas_constant*temperature/g
    p=p0*math.exp(-height/h)
    return p,p/(gas_constant*temperature),h


if __name__=="__main__":
    print("height_m,pressure_Pa,density_kg_m3,scale_height_m")
    for z in range(0,10001,500):
        print(z,*profile(101325,288,9.81,287,z),sep=",")
