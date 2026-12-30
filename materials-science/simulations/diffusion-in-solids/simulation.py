"""Conservative periodic 1D diffusion of a synthetic pulse."""
import math


def frames(initial,diffusivity,dx,dt,steps):
    u=list(initial)
    if len(u)<3 or not all(math.isfinite(x) and x>=0 for x in u) or not all(map(math.isfinite,(diffusivity,dx,dt))) or diffusivity<0 or min(dx,dt)<=0 or type(steps) is not int or steps<0:
        raise ValueError("invalid initial values or grid")
    r=diffusivity*dt/dx**2
    if r>.5:
        raise ValueError("explicit diffusion stability limit exceeded")
    for i in range(steps+1):
        yield i*dt,tuple(u)
        if i==steps:
            break
        u=[(1-2*r)*v+r*(u[j-1]+u[(j+1)%len(u)]) for j,v in enumerate(u)]


if __name__=="__main__":
    print("time,peak,total")
    for t,u in frames([0]*10+[1]+[0]*10,1,1,.2,50):
        print(t,max(u),sum(u),sep=",")
