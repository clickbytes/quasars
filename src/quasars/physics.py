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
    """King (2016) maximum luminous mass, his Eq. 6: M_max = 5e10 a^(7/13) eta^(4/13) lam^(-4/13) f5^(-27/26) Msun.
    READ LEVEL: agent's reading of the arXiv HTML (v2, 2026-12-16), Eqs. 4 to 6; reproduced from Eqs. 4 and 5 by
    king_mmax_derived (H_E, E1). Not yet own reading of the journal PDF."""
    return 5e10 * alpha_01 ** (7 / 13) * eta_01 ** (4 / 13) * lam ** (-4 / 13) * f5 ** (-27 / 26)


KING_ABSOLUTE_MAX_MSUN = 2.7e11  # King 2016 section 2.2 (maximal prograde spin, a = 1); same read level as Eq. 6


def king_rsg_cm(m_msun, alpha_01=1.0, eta_01=1.0, lam=1.0):
    """Self-gravity radius of a standard AGN disc, King 2016 Eq. 4 (after Collin-Souffrin and Dumont 1990, not read):
    R_sg = 3e16 alpha^(14/27) eta^(8/27) lam^(-8/27) M8^(1/27) cm. Outside it Toomre's Q falls below 1."""
    return 3e16 * alpha_01 ** (14 / 27) * eta_01 ** (8 / 27) * lam ** (-8 / 27) * (np.asarray(m_msun) / 1e8) ** (1 / 27)


def king_isco_cm(m_msun, f5=1.0):
    """Innermost stable orbit, King 2016 Eq. 5: R_ISCO = 5 f5 G M / c^2 (7.7e13 M8 f5 cm; f5 = 1 near spin 0.6)."""
    return 5 * f5 * G * np.asarray(m_msun) * M_SUN / c**2 * 100.0


def king_mmax_derived(alpha_01=1.0, eta_01=1.0, lam=1.0, f5=1.0):
    """Own derivation (H_E, E1): the mass at which R_ISCO = R_sg, solved exactly from Eqs. 4 and 5 as written above."""
    k = 3e16 * alpha_01 ** (14 / 27) * eta_01 ** (8 / 27) * lam ** (-8 / 27) / (5 * f5 * G * 1e8 * M_SUN / c**2 * 100.0)
    return 1e8 * k ** (27 / 26)


def hills_mass_msun(r_star_rsun=1.0, m_star_msun=1.0):
    """Hills mass (H_E, E2): tidal radius R* (M/M*)^(1/3) equal to the horizon 2GM/c^2 (non-spinning, order-unity
    factors dropped): M_H = (R* c^2 / 2G)^(3/2) / M*^(1/2). Above it the star is swallowed whole, with no flare."""
    r = r_star_rsun * 6.957e8
    m_star = m_star_msun * M_SUN
    return (r * c**2 / (2 * G)) ** 1.5 / np.sqrt(m_star) / M_SUN

# Bolometric correction used for the DR16Q floor (memory: Richards et al. 2006 / Shen et al. 2011 value at 3000 A; ~0.2 dex uncertain)
BC_I_Z2 = 5.15
Z_REF_MI = 2.0  # reference redshift of the DR16Q M_I (K-corrections to z = 2)
NU_I_Z2 = c / 2500e-10  # i-band at z=2 is rest ~2500 A: nu = c/lambda


def lbol_from_mi_z2(m_i):
    """Rough L_bol [W] from M_i(z=2) (AB, H0=67.6): nu L_nu at ~2500 A times BC_I_Z2. Order-of-magnitude (+-0.3 dex)."""
    m_i = np.asarray(m_i, dtype=float)
    d10 = 10 * C.parsec
    l_nu = 4 * np.pi * d10**2 * 10 ** (-0.4 * (m_i + 48.6)) * 1e-3 * 1e0  # erg/s/cm2/Hz -> W/m2/Hz (1e-7 / 1e-4 = 1e-3)
    # Correction 2026-12-16 (docs/hypothesis.md 10.10, SIRA A171): the measured nu L_nu(2500 A) of the Wu and Shen (2022) catalogue is lower than nu L_nu from M_i(z=2) by
    # 0.45 to 0.48 dex at every M_i, a constant factor of about 3 = 1 + z_ref (z_ref = 2). Derived (docs/hypothesis.md 10.11, SIRA A175): Richards et al. (2006)
    # Eq. 4, log(L_nu(2500 A) / 4 pi d^2) = -0.4 [M_i(z=2) + 48.60 + 2.5 log(1+2)], d = 10 pc; the last term is the z = 2 bandpass width.
    return BC_I_Z2 * NU_I_Z2 * l_nu / (1 + Z_REF_MI)


def planck_density():
    """c^5 / (hbar G^2) [kg/m^3]."""
    return c**5 / (hbar * G**2)


def horizon_density_over_planck(m_msun):
    """Mean density inside the Schwarzschild radius, M / (4/3 pi r_s^3), divided by the Planck density. Scales as M^-2."""
    m = np.asarray(m_msun) * M_SUN
    rs = r_schwarzschild(m_msun)
    return m / (4 / 3 * np.pi * rs**3) / planck_density()


def isco_kerr(a):
    """Prograde ISCO radius in GM/c^2 (Bardeen, Press and Teukolsky 1972 formula; own implementation)."""
    z1 = 1 + (1 - a * a) ** (1 / 3) * ((1 + a) ** (1 / 3) + (1 - a) ** (1 / 3))
    z2 = np.sqrt(3 * a * a + z1 * z1)
    return 3 + z2 - np.sqrt((3 - z1) * (3 + z1 + 2 * z2))


def eta_kerr(a):
    """Radiative efficiency 1 - E_isco of a thin disc, E_isco = sqrt(1 - 2/(3 r_isco)) (r in GM/c^2)."""
    return 1 - np.sqrt(1 - 2 / (3 * isco_kerr(a)))


def king_mmax_spin(a, lam=1.0, alpha_01=1.0):
    """M_max with R_ISCO and eta taken from the spin (H_E, E5): King's Eqs. 4 and 5 with f5 = r_isco(a)/5, eta(a)."""
    return king_mmax_derived(alpha_01=alpha_01, eta_01=eta_kerr(a) / 0.1, lam=lam, f5=isco_kerr(a) / 5)


def spin_needed(m_msun, lam=1.0):
    """Smallest prograde spin a in [0, 0.998] with M_max(a, lam) >= m (bisection); None if even a = 0.998 is not enough."""
    if king_mmax_spin(0.0, lam) >= m_msun:
        return 0.0
    if king_mmax_spin(0.998, lam) < m_msun:
        return None
    lo, hi = 0.0, 0.998
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        lo, hi = (lo, mid) if king_mmax_spin(mid, lam) >= m_msun else (mid, hi)
    return hi
