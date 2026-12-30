"""Illustrative near-solar main-sequence scaling."""
import math


def estimate(mass):
    if not math.isfinite(mass) or not .5<=mass<=3:
        raise ValueError("supported illustrative range: 0.5 to 3 solar masses")
    luminosity=mass**3.9
    return luminosity,1e10*mass/luminosity


if __name__=="__main__":
    print("mass_solar,luminosity_solar,lifetime_years")
    for i in range(11):
        mass=.5+i*.25
        print(mass,*estimate(mass),sep=",")
