"""Independent measurement uncertainty budget: synthetic educational model."""
import csv
import math
import sys

def budget(components):
    contributions=[]
    for name, uncertainty, sensitivity in components:
        if not name or not all(map(math.isfinite,(uncertainty,sensitivity))) or uncertainty < 0:
            raise ValueError("invalid uncertainty component")
        contributions.append((sensitivity*uncertainty)**2)
    if not contributions:
        raise ValueError("at least one component required")
    return math.sqrt(math.fsum(contributions)),contributions

def rectangular(halfwidth):
    if not math.isfinite(halfwidth) or halfwidth < 0:
        raise ValueError("invalid interval")
    return halfwidth/math.sqrt(3)

def rows():
    items=[("repeatability",.3,1),("resolution",rectangular(.4*math.sqrt(3)),1)]
    combined, variances=budget(items)
    for (name,u,c),var in zip(items,variances):
        yield name,u,c,var,combined


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(['component', 'standard_uncertainty', 'sensitivity', 'variance_contribution', 'combined_standard_uncertainty'])
    writer.writerows(rows())
