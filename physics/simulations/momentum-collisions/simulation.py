"""One-dimensional isolated two-body collision model."""
import math


def collide(m1,m2,u1,u2,e):
    if not all(map(math.isfinite,(m1,m2,u1,u2,e))) or min(m1,m2)<=0 or not 0<=e<=1 or u1<u2:
        raise ValueError("positive masses, approaching bodies, restitution in [0,1]")
    scale=max(m1,m2)
    a,b=m1/scale,m2/scale
    w=a/(a+b)
    center=w*u1+(1-w)*u2
    rel=e*(u1-u2)
    return center-(1-w)*rel,center+w*rel


if __name__ == "__main__":
    print("restitution,v1_m_s,v2_m_s")
    for i in range(11):
        e=i/10
        print(e,*collide(1,2,3,0,e),sep=",")
