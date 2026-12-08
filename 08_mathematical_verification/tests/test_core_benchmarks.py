"""Independent analytical reference values and bounded numerical tolerances."""
import importlib.util
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("core_benchmarks", ROOT/"07_mathematical_computing/python/core_benchmarks.py")
b = importlib.util.module_from_spec(spec)
spec.loader.exec_module(b)


def test_svd():
    r = b.svd_benchmark()
    assert np.allclose(r["singular_values"],[4,1,.01],rtol=1e-12,atol=1e-14)
    assert abs(r["condition"]-400)<1e-10
    assert np.allclose(r["solution"],[1,2,3],rtol=1e-12)
    assert max(r["reconstruction_error"],r["residual"])<1e-12


def test_lyapunov():
    r = b.lyapunov_benchmark()
    assert np.allclose(r["eigenvalues"],[-3,-1],atol=1e-12)
    assert r["certificate_max_eigenvalue"]<=-2+1e-12


def test_cn_convergence():
    r = b.ode_benchmark()
    assert all(1.95<p<2.05 for p in r["orders"])
    assert r["errors"][-1]<1e-4
    assert r["conservation_error"]<1e-12


def test_inverse_rank_and_effective_rate():
    r = b.inverse_benchmark()
    assert r["rank"]==1
    assert r["scaling_error"]<1e-14
    assert abs(r["effective_rate"]-.5)<1e-12


def test_gaussian_update():
    r = b.inference_benchmark()
    assert abs(r["posterior_mean"]-4/3)<1e-12
    assert abs(r["posterior_variance"]-1/3)<1e-12


def test_uq_seeded():
    r = b.uq_benchmark()
    assert abs(r["mean"]-1)<5*r["mean_standard_error"]
    assert abs(r["variance"]-4)<5*r["variance_standard_error"]
    assert r==b.uq_benchmark()


def test_constrained_control():
    r = b.control_benchmark()
    assert abs(r["control"]+.75)<1e-12
    assert abs(r["cost"]-2.125)<1e-12
    assert abs(r["cost"]-r["grid_min"])<1e-12
    assert abs(r["lower_bound_kkt_multiplier"]-1)<1e-12
    assert r["constraint_violation"]==0


def test_physics_constrained_estimation():
    r = b.physics_estimation_benchmark()
    assert np.allclose(r["estimate"],[1.6,.8],atol=1e-12)
    assert r["physics_residual"]<1e-12
    assert r["normal_equation_residual"]<1e-12
    assert abs(r["data_squared_error"]-.8)<1e-12

def test_cn_against_independent_modal_solution():
    # For each eigenmode -lambda, CN multiplies by (1-h*lambda/2)/(1+h*lambda/2).
    for n in (16, 32, 64, 128):
        q1 = ((1-1/(2*n))/(1+1/(2*n)))**n
        q3 = ((1-3/(2*n))/(1+3/(2*n)))**n
        expected = np.array([q1+q3, q1-q3])/2
        a = np.array([[-2., 1.], [1., -2.]])
        actual = b._cn(a, np.array([1., 0.]), n)
        assert np.allclose(actual, expected, rtol=1e-12, atol=1e-14)
