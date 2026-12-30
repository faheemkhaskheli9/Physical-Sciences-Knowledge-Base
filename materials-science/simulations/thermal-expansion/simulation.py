"""Ideal unconstrained isotropic thermal expansion."""
import math


def expansion(length,alpha,delta_t):
    if not all(map(math.isfinite,(length,alpha,delta_t))) or length<=0:
        raise ValueError("finite parameters and positive reference length required")
    strain=alpha*delta_t
    if abs(strain)>.01:
        raise ValueError("outside small-strain illustration")
    return length*strain,3*strain


if __name__=="__main__":
    print("delta_T_K,delta_L_m,first_order_volume_strain")
    for t in range(-50,51,10):
        print(t,*expansion(2,1e-5,t),sep=",")
