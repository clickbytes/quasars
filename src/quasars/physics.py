"""Black-hole formulas from CODATA constants (scipy.constants). Every function states its formula."""
from __future__ import annotations
import numpy as np
from scipy import constants as C

G, c, hbar, k_B, m_p, sigma_T = C.G, C.c, C.hbar, C.k, C.m_p, C.physical_constants["Thomson cross section"][0]
M_SUN = 1.988475e30  # kg, IAU nominal GM_sun / G with CODATA G (nominal value; GM_sun = 1.3271244e20 m3/s2)
YEAR = C.Julian_year
L_SUN = 3.828e26  # W, IAU 2015 nominal


def l_edd(m_msun):
    """Eddington luminosity [W] = 4 pi G M m_p c / sigma_T (pure hydrogen, electron scattering)."""
    return 4 * np.pi * G * np.asarray(m_msun) * M_SUN * m_p * c / sigma_T


def mass_floor_from_lbol(l_bol_w):
    """Smallest mass [Msun] that can radiate l_bol at the Eddington limit (lambda_Edd = 1)."""
    return np.asarray(l_bol_w) / l_edd(1.0)


def r_schwarzschild(m_msun):
    """2 G M / c^2 [m]."""
    return 2 * G * np.asarray(m_msun) * M_SUN / c**2


def hawking_temperature(m_msun):
    """hbar c^3 / (8 pi G M k_B) [K]."""
    return hbar * c**3 / (8 * np.pi * G * np.asarray(m_msun) * M_SUN * k_B)


def hawking_lifetime_yr(m_msun):
    """5120 pi G^2 M^3 / (hbar c^4) [yr]; vacuum, photons-only-free simplification, no greybody factors."""
    return 5120 * np.pi * G**2 * (np.asarray(m_msun) * M_SUN) ** 3 / (hbar * c**4) / YEAR


def salpbetime_yr(eps=0.1):
    """Salpeter e-folding time = eps/(1-eps) * sigma_T c / (4 pi G m_p) [yr] at lambda_Edd = 1."""
    return eps / (1 - eps) * sigma_T * c / (4 * np.pi * G * m_p) / YEAR


def compactness(m_msun, r_m):
    """G M / (c^2 R), dimensionless; 0.5 at the horizon."""
    return G * np.asarray(m_msun) * M_SUN / (c**2 * np.asarray(r_m))


def king_mmax_msun(alpha_01=1.0, eta_01=1.0, lam=1.0, f5=1.0):
    """King (2016) maximum luminous mass, M_max = 5e10 a^(7/13) eta^(4/13) lam^(-4/13) f5^(-27/26) Msun.
    READ LEVEL: memory (task statement). Equation number NOT yet verified; no gate may use this until it is (plan, iteration 4)."""
    return 5e10 * alpha_01 ** (7 / 13) * eta_01 ** (4 / 13) * lam ** (-4 / 13) * f5 ** (-27 / 26)


KING_ABSOLUTE_MAX_MSUN = 2.7e11  # memory, same caveat

# Bolometric correction used for the DR16Q floor (memory: Richards et al. 2006 / Shen et al. 2011 value at 3000 A; ~0.2 dex uncertain)
BC_I_Z2 = 5.15
NU_I_Z2 = c / 2500e-10  # i-band at z=2 is rest ~2500 A: nu = c/lambda


def lbol_from_mi_z2(m_i):
    """Rough L_bol [W] from M_i(z=2) (AB, H0=67.6): nu L_nu at ~2500 A times BC_I_Z2. Order-of-magnitude (+-0.3 dex)."""
    m_i = np.asarray(m_i, dtype=float)
    d10 = 10 * C.parsec
    l_nu = 4 * np.pi * d10**2 * 10 ** (-0.4 * (m_i + 48.6)) * 1e-3 * 1e0  # erg/s/cm2/Hz -> W/m2/Hz (1e-7 / 1e-4 = 1e-3)
    return BC_I_Z2 * NU_I_Z2 * l_nu * 1.0


def planck_density():
    """c^5 / (hbar G^2) [kg/m^3]."""
    return c**5 / (hbar * G**2)


def horizon_density_over_planck(m_msun):
    """Mean density inside the Schwarzschild radius, M / (4/3 pi r_s^3), divided by the Planck density. Scales as M^-2."""
    m = np.asarray(m_msun) * M_SUN
    rs = r_schwarzschild(m_msun)
    return m / (4 / 3 * np.pi * rs**3) / planck_density()
