"""Ideal single-acid equilibrium with water autoionization; educational."""
import math

KW=1e-14


def equilibrium(total,ka):
    if not all(map(math.isfinite,(total,ka))) or not 0<=total<=1 or not 1e-14<=ka<=1:
        raise ValueError("model supports 0 <= C <= 1, 1e-14 <= Ka <= 1")
    lo,hi=math.sqrt(KW),total+math.sqrt(KW)
    for _ in range(90):
        h=(lo+hi)/2
        if h-total*ka/(ka+h)-KW/h>0:
            hi=h
        else:
            lo=h
    h=(lo+hi)/2
    anion=total*ka/(ka+h)
    return h,anion,total-anion,KW/h


if __name__=="__main__":
    print("C_mol_L,H3O_mol_L,A_mol_L,HA_mol_L,OH_mol_L")
    for c in (0,1e-8,1e-6,1e-4,.01):
        print(c,*equilibrium(c,1e-5),sep=",")
