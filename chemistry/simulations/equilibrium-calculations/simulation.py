"""Ideal A <-> B equilibrium composition; concentrations in mol/L."""
import math


def equilibrium(initial_a, initial_b, constant):
    if not all(math.isfinite(v) for v in (initial_a, initial_b, constant)):
        raise ValueError("finite inputs required")
    if min(initial_a, initial_b) < 0 or constant <= 0:
        raise ValueError("nonnegative concentrations and positive K required")
    total = initial_a + initial_b
    if not math.isfinite(total):
        raise ValueError("total concentration outside numerical range")
    if constant >= 1:
        b = total / (1 + 1 / constant)
        a = b / constant
    else:
        a = total / (1 + constant)
        b = a * constant
    return a, b


if __name__ == "__main__":
    print("K,A_mol_L,B_mol_L")
    for k in (0.01, 0.1, 0.5, 1, 2, 10, 100):
        print(k, *equilibrium(0.8, 0, k), sep=",")
