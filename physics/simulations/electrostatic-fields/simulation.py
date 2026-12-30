"""Point-charge electrostatic field and potential in a plane."""
import math

K=8.9875517923e9


def field(charges,x,y):
    if not all(map(math.isfinite,(x,y))):
        raise ValueError("finite observation coordinates required")
    ex=ey=potential=0.
    for q,cx,cy in charges:
        if not all(map(math.isfinite,(q,cx,cy))):
            raise ValueError("finite charge and coordinates required")
        dx,dy=x-cx,y-cy
        distance=math.hypot(dx,dy)
        if distance==0:
            raise ValueError("point-charge singularity")
        magnitude=K*q/distance/distance
        ex+=magnitude*dx/distance
        ey+=magnitude*dy/distance
        potential+=K*q/distance
    return ex,ey,potential


if __name__=="__main__":
    print("x_m,y_m,Ex_N_C,Ey_N_C,potential_V")
    for i in range(-10,11):
        x=i/10
        print(x,.5,*field([(1e-9,-1,0),(-1e-9,1,0)],x,.5),sep=",")
