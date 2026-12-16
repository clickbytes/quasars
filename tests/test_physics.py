import numpy as np
from quasars import physics as p


def test_eddington_1e9():           # task control: 1.3e40 W
    assert np.isclose(p.l_edd(1e9), 1.3e40, rtol=0.05)  # task value has 2 significant figures


def test_salpeter_time():           # task control: 5.0e7 yr (eps=0.1)
    assert np.isclose(p.salpbetime_yr(0.1), 5.0e7, rtol=0.01)


def test_hawking_lifetimes():       # task controls: 2.1e67, 1.3e87, 2.1e94 yr
    assert np.isclose(p.hawking_lifetime_yr(1), 2.1e67, rtol=0.02)
    assert np.isclose(p.hawking_lifetime_yr(4e6), 1.3e87, rtol=0.05)
    assert np.isclose(p.hawking_lifetime_yr(1e9), 2.1e94, rtol=0.02)


def test_hawking_temperature_below_cmb():
    assert np.isclose(p.hawking_temperature(1e9), 6.2e-17, rtol=0.02) and p.hawking_temperature(1e9) < 2.725


def test_floor_inverts_ledd():
    m = np.array([10.0, 1e6, 1e10])
    assert np.allclose(p.mass_floor_from_lbol(p.l_edd(m)), m, rtol=1e-12)


def test_king_central_value():      # memory-level formula: central value equals the prefactor
    assert p.king_mmax_msun() == 5e10


def test_horizon_compactness():
    m = 10.0
    assert np.isclose(p.compactness(m, p.r_schwarzschild(m)), 0.5)


def test_horizon_density_scales_inverse_square():  # exact scaling M^-2
    r = p.horizon_density_over_planck(np.array([1.0, 10.0, 1e9]))
    assert np.isclose(r[0] / r[1], 100.0) and np.isclose(r[1] / r[2], 1e16)


def test_horizon_density_values():                  # own arithmetic recorded in docs/hypothesis.md section 9
    assert np.isclose(p.horizon_density_over_planck(1e9), 3.57e-96, rtol=0.01)
    assert np.isclose(p.planck_density(), 5.155e96, rtol=0.01)


def test_king_eq6_follows_from_eqs_4_and_5():      # H_E, E1: exponents and prefactor of Eq. 6 from R_sg = R_ISCO
    base = p.king_mmax_derived()
    assert 4e10 < base < 6e10
    for kw, expo in (("alpha_01", 7 / 13), ("eta_01", 4 / 13), ("lam", -4 / 13), ("f5", -27 / 26)):
        assert np.isclose(p.king_mmax_derived(**{kw: 2.0}) / base, 2.0 ** expo, rtol=1e-12)
    m = p.king_mmax_derived()
    assert np.isclose(p.king_rsg_cm(m), p.king_isco_cm(m), rtol=1e-9)


def test_isco_matches_king_eq5_number():          # King writes 7.7e13 M8 f5 cm; 5 GM/c^2 is 7.38e13: 4 % apart (hypothesis section 10)
    assert np.isclose(p.king_isco_cm(1e8), 7.7e13, rtol=0.05) and not np.isclose(p.king_isco_cm(1e8), 7.7e13, rtol=0.03)


def test_hills_mass_of_the_sun():                 # H_E, E2: about 1e8 Msun
    assert 0.33e8 < p.hills_mass_msun() < 3e8
    assert np.isclose(p.hills_mass_msun(8.0, 1.0) / p.hills_mass_msun(), 8.0 ** 1.5)   # a giant is torn apart by heavier holes


def test_no_disc_above_king_mass():               # failure test: above M_max the disc lies wholly outside R_sg
    m = 1.01 * p.king_mmax_derived()
    assert p.king_isco_cm(m) > p.king_rsg_cm(m)

def test_kerr_isco_and_efficiency():               # Bardeen-Press-Teukolsky: 6 at a = 0, 1 at a = 1; eta(0) = 5.72 %
    assert np.isclose(p.isco_kerr(0.0), 6.0) and np.isclose(p.isco_kerr(1.0), 1.0)
    assert np.isclose(p.isco_kerr(0.6), 3.829, atol=1e-3) and np.isclose(p.eta_kerr(0.0), 0.0572, atol=1e-4)


def test_spin_needed_by_l1_floors():                # H_E, E5: the four L-1 floors at lambda = 1
    need = [p.spin_needed(m) for m in (7.228e10, 5.260e10, 5.140e10, 5.082e10)]
    assert 0.65 < need[0] < 0.67 and all(0.39 < x < 0.44 for x in need[1:])
    assert all(p.spin_needed(m / 10 ** 0.3) < 0.05 for m in (7.228e10, 5.260e10))


def test_no_spin_is_enough_above_the_thorne_limit_mass():   # failure test: above M_max(0.998) there is no solution
    assert p.spin_needed(1.01 * p.king_mmax_spin(0.998)) is None

def test_isco_inverts_king_pringle_relation_11():  # King & Pringle 2006 eq. 11: a = (x^1/2 / 3)[4 - (3x - 2)^1/2]
    for a in (0.0, 0.29, 0.6, 0.9, 0.998):
        x = p.isco_kerr(a)
        assert np.isclose(np.sqrt(x) / 3 * (4 - np.sqrt(3 * x - 2)), a, atol=1e-9)
    assert np.isclose(np.sqrt(5) / 3 * (4 - np.sqrt(13)), 0.294, atol=1e-3)   # f5 = 1 is a = 0.29, not 0.6


def test_lbol_from_mi_matches_catalogue_medians():
    """Wu and Shen (2022) medians for 1.5 < z < 3 quasars: M_I = -27 has log L_bol = 46.67 and M_I = -25 has 45.92 (computed 2026-12-16, docs/hypothesis.md 10.10). Before the factor-3 correction the function gave 47.16 and 46.42."""
    for m_i, expected in ((-27.0, 46.67), (-25.0, 45.92)):
        assert abs(np.log10(p.lbol_from_mi_z2(m_i) * 1e7) - expected) < 0.1
