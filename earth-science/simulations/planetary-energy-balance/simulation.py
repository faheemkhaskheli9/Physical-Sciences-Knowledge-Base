"""Zero-dimensional planetary radiative equilibrium."""
import math

SIGMA=5.670374419e-8


def equilibrium(solar,albedo):
    if not all(map(math.isfinite,(solar,albedo))) or solar<=0 or not 0<=albedo<=1:
        raise ValueError("positive finite solar flux and albedo in [0,1] required")
    absorbed=solar*(1-albedo)/4
    temp=(absorbed/SIGMA)**.25
    return absorbed,temp


if __name__=="__main__":
    print("albedo,absorbed_W_m2,effective_temperature_K")
    for i in range(11):
        a=i/10
        print(a,*equilibrium(1361,a),sep=",")
