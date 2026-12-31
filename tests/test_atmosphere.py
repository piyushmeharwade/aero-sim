import pytest

from aero_sim.atmosphere import isa_atmosphere


def test_sea_level():
    T_K, P_Pa, rho_kg_m3, a_mps = isa_atmosphere(0.0)
    assert T_K == pytest.approx(288.15, abs=0.01)
    assert P_Pa == pytest.approx(101325.00, abs=0.01)
    assert rho_kg_m3 == pytest.approx(1.2250, abs=0.0001)
    assert a_mps == pytest.approx(340.29, abs=0.01)


def test_mid_troposphere():
    T_K, P_Pa, rho_kg_m3, a_mps = isa_atmosphere(5000.0)
    assert T_K == pytest.approx(255.65, abs=0.01)
    assert P_Pa == pytest.approx(54019.88, abs=0.01)
    assert rho_kg_m3 == pytest.approx(0.7361, abs=0.0001)
    assert a_mps == pytest.approx(320.53, abs=0.01)


def test_tropopause_smooth():
    _, P_below, _, _ = isa_atmosphere(10999.9)
    _, P_at_11k, _, _ = isa_atmosphere(11000.0)
    assert P_below > P_at_11k
    assert P_below == pytest.approx(P_at_11k, abs=1.0)


def test_tropopause():
    T_K, P_Pa, rho_kg_m3, a_mps = isa_atmosphere(11000.0)
    assert T_K == pytest.approx(216.65, abs=0.01)
    assert P_Pa == pytest.approx(22632.03, abs=0.01)
    assert rho_kg_m3 == pytest.approx(0.3639, abs=0.0001)
    assert a_mps == pytest.approx(295.07, abs=0.01)


def test_lower_stratosphere():
    T_K, P_Pa, rho_kg_m3, a_mps = isa_atmosphere(15000.0)
    assert T_K == pytest.approx(216.65, abs=0.01)
    assert P_Pa == pytest.approx(12044.55, abs=0.01)
    assert rho_kg_m3 == pytest.approx(0.1937, abs=0.0001)
    assert a_mps == pytest.approx(295.07, abs=0.01)


def test_model_top():
    T_K, P_Pa, rho_kg_m3, a_mps = isa_atmosphere(20000.0)
    assert T_K == pytest.approx(216.65, abs=0.01)
    assert P_Pa == pytest.approx(5474.87, abs=0.01)
    assert rho_kg_m3 == pytest.approx(0.0880, abs=0.0001)
    assert a_mps == pytest.approx(295.07, abs=0.01)


def test_out_of_range():
    with pytest.raises(ValueError):
        isa_atmosphere(-1.0)
    with pytest.raises(ValueError):
        isa_atmosphere(20001.0)


def test_tropopause_continuity() -> None:
    _, P_below, _, _ = isa_atmosphere(10999.9)
    _, P_above, _, _ = isa_atmosphere(11000.1)
    assert P_below > P_above
    assert P_below == pytest.approx(P_above, abs=1.0)


def test_non_finite_inputs() -> None:
    with pytest.raises(ValueError):
        isa_atmosphere(float("nan"))
    with pytest.raises(ValueError):
        isa_atmosphere(float("inf"))
    with pytest.raises(ValueError):
        isa_atmosphere(float("-inf"))
