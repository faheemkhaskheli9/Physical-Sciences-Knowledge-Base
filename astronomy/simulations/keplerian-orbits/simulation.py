"""Focus-centered ellipse sampled at equal mean-anomaly intervals."""
import math


def position(a,e,mean):
    if not all(map(math.isfinite,(a,e,mean))) or a<=0 or not 0<=e<1:
        raise ValueError("positive semimajor axis, eccentricity in [0,1)")
    m=mean%math.tau
    lo,hi=0.,math.tau
    for _ in range(70):
        mid=(lo+hi)/2
        if mid-e*math.sin(mid)<m:
            lo=mid
        else:
            hi=mid
    angle=(lo+hi)/2
    return a*(math.cos(angle)-e),a*math.sqrt(1-e*e)*math.sin(angle),angle


if __name__=="__main__":
    print("mean_anomaly_rad,x,y,eccentric_anomaly_rad")
    for i in range(40):
        m=math.tau*i/40
        print(m,*position(1,.5,m),sep=",")
