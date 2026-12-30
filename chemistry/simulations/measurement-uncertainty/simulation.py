"""Reproducible synthetic repeatability study; arbitrary measurement units."""
import math
import random
import statistics


def summarize(values):
    values = tuple(values)
    if len(values) < 2 or not all(map(math.isfinite, values)):
        raise ValueError("at least two finite observations required")
    mean = statistics.mean(values)
    sd = statistics.stdev(values)
    return mean, sd, sd / math.sqrt(len(values))


def simulate(n, mean=10.0, sd=0.1, seed=42):
    if type(n) is not int or n < 2 or not math.isfinite(mean) or not math.isfinite(sd) or sd < 0:
        raise ValueError("n >= 2, finite mean and nonnegative sd required")
    rng = random.Random(seed)
    return summarize(rng.gauss(mean, sd) for _ in range(n))


if __name__ == "__main__":
    print("n,mean,sample_sd,type_A_standard_uncertainty")
    for n in (5, 10, 30, 100, 300):
        print(n, *simulate(n), sep=",")
