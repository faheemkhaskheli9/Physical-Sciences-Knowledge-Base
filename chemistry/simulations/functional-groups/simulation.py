"""Count selected explicit bond motifs in a toy molecular graph."""
from collections import Counter


def motifs(atoms, bonds):
    if any(a not in {"C","H","O","N"} for a in atoms):
        raise ValueError("unsupported element label")
    counts = Counter({"carbonyl":0,"carbon_double":0,"hydroxyl_bond":0})
    seen = set()
    for i,j,order in bonds:
        if type(i) is not int or type(j) is not int or not (0<=i<len(atoms) and 0<=j<len(atoms)) or i==j or type(order) is not int or order not in (1,2,3):
            raise ValueError("invalid bond")
        key=tuple(sorted((i,j)))
        if key in seen:
            raise ValueError("duplicate edge")
        seen.add(key)
        labels=sorted((atoms[i],atoms[j]))
        if order==2 and labels==["C","O"]:
            counts["carbonyl"]+=1
        elif order==2 and labels==["C","C"]:
            counts["carbon_double"]+=1
        elif order==1 and labels==["H","O"]:
            counts["hydroxyl_bond"]+=1
    return dict(counts)


if __name__=="__main__":
    print("example,motif,count")
    for name,atoms,bonds in [("carbonyl",["C","O"],[(0,1,2)]),("hydroxyl",["C","O","H"],[(0,1,1),(1,2,1)]),("carbon_double",["C","C"],[(0,1,2)])]:
        for motif,count in motifs(atoms,bonds).items():
            print(name,motif,count,sep=",")
