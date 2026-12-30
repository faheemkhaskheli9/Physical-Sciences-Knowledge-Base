"""Grouped molecular benchmark splits. Synthetic educational model."""
import csv
import sys
import random

def split(groups, test_count, seed=42):
    unique = sorted(set(groups))
    if not 0 < test_count < len(unique):
        raise ValueError("test count must leave groups in both partitions")
    held = set(random.Random(seed).sample(unique, test_count))
    return ["test" if g in held else "train" for g in groups]

def rows():
    groups = ["A", "B", "A", "C", "D", "B"]
    for i, (g, p) in enumerate(zip(groups, split(groups, 1))):
        yield i, g, p


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(["row","group","partition"])
    writer.writerows(rows())
