"""Educational calculations for idealized chemistry models, not lab instructions."""
from math import exp, isfinite, log, log10


def _finite(*values):
    if not all(isfinite(v) for v in values):
        raise ValueError("Inputs must be finite")


def _nonnegative(*values):
    _finite(*values)
    if any(v < 0 for v in values):
        raise ValueError("Inputs must be nonnegative")


def moles(mass_g: float, molar_mass_g_mol: float) -> float:
    """Amount in mol from mass in g and molar mass in g/mol."""
    _nonnegative(mass_g, molar_mass_g_mol)
    if molar_mass_g_mol == 0:
        raise ValueError("Molar mass must be positive")
    return mass_g / molar_mass_g_mol


def molarity(amount_mol: float, solution_volume_l: float) -> float:
    """Amount concentration in mol/L of final solution."""
    _nonnegative(amount_mol, solution_volume_l)
    if solution_volume_l == 0:
        raise ValueError("Solution volume must be positive")
    return amount_mol / solution_volume_l


def gibbs_energy(delta_h_kj_mol: float, delta_s_kj_mol_k: float, temperature_k: float) -> float:
    """Gibbs energy change in kJ/mol from enthalpy, entropy and absolute temperature."""
    _finite(delta_h_kj_mol, delta_s_kj_mol_k, temperature_k)
    if temperature_k <= 0:
        raise ValueError("Absolute temperature must be positive")
    return delta_h_kj_mol - temperature_k * delta_s_kj_mol_k


def first_order_remaining(initial_amount: float, rate_per_s: float, time_s: float) -> float:
    """Remaining quantity in initial units, assuming ideal first-order decay."""
    _nonnegative(initial_amount, rate_per_s, time_s)
    return initial_amount * exp(-rate_per_s * time_s)


def ph_from_activity(h_activity: float) -> float:
    """pH from dimensionless hydrogen-ion activity, not concentration."""
    _finite(h_activity)
    if h_activity <= 0:
        raise ValueError("Activity must be positive")
    return -log10(h_activity)


def half_life(rate_per_s: float) -> float:
    """First-order half-life in seconds."""
    _finite(rate_per_s)
    if rate_per_s <= 0:
        raise ValueError("Rate must be positive")
    return log(2) / rate_per_s
