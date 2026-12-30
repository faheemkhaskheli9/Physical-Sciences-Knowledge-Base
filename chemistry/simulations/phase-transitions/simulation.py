"""Hypothetical liquid-vapor equilibrium curve (SI units)."""
import math

R = 8.31446261815324


def vapor_pressure(reference_pressure, reference_temperature, temperature, enthalpy):
    values = (reference_pressure, reference_temperature, temperature, enthalpy)
    if not all(math.isfinite(v) and v > 0 for v in values):
        raise ValueError("positive finite pressure, temperatures and enthalpy required")
    log_p = math.log(reference_pressure) + enthalpy / R * (
        1 / reference_temperature - 1 / temperature)
    try:
        result = math.exp(log_p)
    except OverflowError as exc:
        raise ValueError("pressure outside numerical range") from exc
    if not math.isfinite(result) or result <= 0:
        raise ValueError("pressure outside numerical range")
    return result


if __name__ == "__main__":
    print("temperature_K,vapor_pressure_Pa")
    for t in range(280, 321, 2):
        print(t, vapor_pressure(20000, 300, t, 30000), sep=",")
