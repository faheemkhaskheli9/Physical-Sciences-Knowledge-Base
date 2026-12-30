"""Ideal-gas pressure sweep; SI units."""
import math

R = 8.31446261815324


def pressure(amount, temperature, volume):
    if not all(map(math.isfinite, (amount, temperature, volume))) or amount < 0 or min(temperature, volume) <= 0:
        raise ValueError("finite nonnegative amount and positive temperature/volume required")
    return amount * R * temperature / volume


if __name__ == "__main__":
    print("volume_m3,pressure_Pa")
    for i in range(1, 21):
        v = i * 0.005
        print(v, pressure(1, 300, v), sep=",")
