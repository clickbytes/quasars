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
