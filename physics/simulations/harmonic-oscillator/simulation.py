"""Analytic undamped oscillator; SI units."""
import math


def sample(mass, stiffness, amplitude, time):
    if not all(map(math.isfinite, (mass, stiffness, amplitude, time))) or min(mass, stiffness) <= 0 or time < 0:
        raise ValueError("finite positive mass/stiffness and nonnegative time required")
    w = math.sqrt(stiffness / mass)
    x = amplitude * math.cos(w * time)
    v = -amplitude * w * math.sin(w * time)
    return x, v, 0.5 * mass * v**2 + 0.5 * stiffness * x**2


if __name__ == "__main__":
    print("time_s,position_m,velocity_m_s,energy_J")
    for i in range(101):
        t = i * 0.05
        print(t, *sample(1, 4, 0.5, t), sep=",")
