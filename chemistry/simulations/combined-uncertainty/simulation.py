"""Linear two-input covariance propagation."""
import math


def combined(a,b,ux,uy,rho=0):
    if not all(map(math.isfinite,(a,b,ux,uy,rho))) or min(ux,uy)<0 or not -1<=rho<=1:
        raise ValueError("finite sensitivities, nonnegative uncertainties and valid correlation required")
    x,y=a*ux,b*uy
    return math.hypot(x+rho*y,y*math.sqrt(max(0,1-rho*rho)))


if __name__=="__main__":
    print("correlation,combined_standard_uncertainty")
    for i in range(-10,11):
        rho=i/10
        print(rho,combined(1,1,3,4,rho),sep=",")
