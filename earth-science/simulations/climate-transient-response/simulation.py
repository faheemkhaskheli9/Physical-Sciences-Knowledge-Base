"""Linear climate energy-balance response: synthetic educational model."""
import csv
import math
import sys

def response(t, forcing, feedback, capacity):
    if not all(map(math.isfinite,(t,forcing,feedback,capacity))) or t < 0 or min(feedback,capacity) <= 0:
        raise ValueError("invalid response parameters")
    temp = -(forcing/feedback)*math.expm1(-t*feedback/capacity)
    return temp, forcing-feedback*temp

def rows():
    for t in range(21):
        yield t,*response(t,2,1,4)


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(['normalized_time', 'temperature_anomaly', 'net_energy_flux'])
    writer.writerows(rows())
