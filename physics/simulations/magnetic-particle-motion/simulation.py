"""Analytic planar Lorentz motion with uniform axial magnetic field."""
import math


def sample(charge_mass,field,speed,time):
    if not all(map(math.isfinite,(charge_mass,field,speed,time))) or min(speed,time)<0:
        raise ValueError("finite parameters, nonnegative speed and time required")
    w=charge_mass*field
    if w==0:
        return speed*time,0.,speed,0.
    angle=w*time
    return speed*math.sin(angle)/w,-2*speed*math.sin(angle/2)**2/w,speed*math.cos(angle),-speed*math.sin(angle)


if __name__=="__main__":
    print("time,x,y,vx,vy")
    for i in range(101):
        t=math.tau*i/100
        print(t,*sample(1,1,1,t),sep=",")
