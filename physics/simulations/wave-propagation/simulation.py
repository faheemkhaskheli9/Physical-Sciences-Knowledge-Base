"""Centered 1D wave solver with fixed boundaries and zero initial velocity."""
import math


def frames(length=1., speed=1., cells=80, dt=.01, steps=100):
    if not all(math.isfinite(v) and v>0 for v in (length,speed,dt)) or type(cells) is not int or cells<2 or type(steps) is not int or steps<0:
        raise ValueError("invalid mesh, physics or duration")
    dx=length/cells
    r=speed*dt/dx
    if r>1:
        raise ValueError("CFL limit exceeded")
    u=[0.]+[math.sin(math.pi*i/cells) for i in range(1,cells)]+[0.]
    previous=[0.]+[u[i]+.5*r*r*(u[i-1]-2*u[i]+u[i+1]) for i in range(1,cells)]+[0.]
    for n in range(steps+1):
        yield n*dt,tuple(u)
        if n == steps:
            break
        nxt=[0.]+[2*u[i]-previous[i]+r*r*(u[i-1]-2*u[i]+u[i+1]) for i in range(1,cells)]+[0.]
        previous,u=u,nxt


if __name__ == "__main__":
    print("time_s,midpoint_displacement")
    for t,u in frames():
        print(t,u[len(u)//2],sep=",")
