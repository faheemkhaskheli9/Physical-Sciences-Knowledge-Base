"""Molecular graph topology descriptors. Synthetic educational model."""
import csv
import sys
def descriptors(n, edges):
    if not isinstance(n, int) or n < 1:
        raise ValueError("positive node count required")
    adjacency = [set() for _ in range(n)]
    for a, b in edges:
        if not (0 <= a < n and 0 <= b < n) or a == b or b in adjacency[a]:
            raise ValueError("invalid or duplicate edge")
        adjacency[a].add(b)
        adjacency[b].add(a)
    e = sum(map(len, adjacency)) // 2
    remaining = set(range(n))
    components = 0
    while remaining:
        components += 1
        stack = [remaining.pop()]
        while stack:
            neighbors = adjacency[stack.pop()] & remaining
            remaining.difference_update(neighbors)
            stack.extend(neighbors)
    return n, e, components, e - n + components, 2 * e / n

def rows():
    for name, n, edges in [("path", 3, [(0, 1), (1, 2)]), ("triangle", 3, [(0, 1), (1, 2), (2, 0)]), ("isolated", 2, [])]:
        yield (name, *descriptors(n, edges))


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(["graph","nodes","edges","components","cycle_rank","mean_degree"])
    writer.writerows(rows())
