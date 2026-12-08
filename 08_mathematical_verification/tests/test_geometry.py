import importlib.util
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    import sys
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


torus_mod = load("03_mathematical_examples/differential_geometry/torus_geometry.py", "torus_geometry")
geo_mod = load("07_mathematical_computing/python/geodesic.py", "geodesic")
gb_mod = load("04_mathematical_reproductions/gauss_bonnet/verify.py", "gauss_bonnet")
eng_mod = load("10_mathematical_engineering_applications/infrastructure_viability/model.py", "infra_model")


def test_torus_metric_and_curvature_outer_equator():
    t = torus_mod.Torus(2.0, 0.75)
    g = t.metric(0.0)
    assert math.isclose(g[0][0], 2.75**2, rel_tol=1e-14)
    assert math.isclose(g[1][1], 0.75**2, rel_tol=1e-14)
    expected = 1.0 / (0.75 * 2.75)
    assert math.isclose(t.gaussian_curvature(0.0), expected, rel_tol=1e-14)


def test_torus_curvature_changes_sign():
    t = torus_mod.Torus(2.0, 0.75)
    assert t.gaussian_curvature(0.0) > 0
    assert t.gaussian_curvature(math.pi) < 0


def test_gauss_bonnet_benchmarks():
    sphere, sphere_error = gb_mod.sphere_gauss_bonnet(n=120)
    torus, torus_error = gb_mod.torus_gauss_bonnet(n=120)
    assert sphere_error < 2e-3
    assert torus_error < 1e-10


def test_geodesic_energy_conservation_short_run():
    path = geo_mod.integrate(h=2e-3, steps=1000)
    e0 = geo_mod.energy(path[0])
    e1 = geo_mod.energy(path[-1])
    assert abs(e1-e0)/abs(e0) < 1e-9


def test_engineering_state_stays_bounded_for_reference_case():
    ts, xs = eng_mod.simulate_reference(t_end=12.0, h=0.02)
    assert len(ts) == len(xs)
    assert all(0.0 <= xi <= 1.2 for x in xs for xi in x)


def test_reference_integrator_reaches_requested_horizon():
    for horizon, step in [(1.0, 0.3), (0.1, 1.0), (1.0, 0.6), (1.0, 0.25)]:
        ts, xs = eng_mod.simulate_reference(t_end=horizon, h=step)
        assert ts[-1] == horizon
        assert len(ts) == len(xs)
        assert all(0 < b - a <= step + 1e-14 for a, b in zip(ts, ts[1:]))
        expected = eng_mod.rk4_step(ts[-2], xs[-2], ts[-1] - ts[-2])
        assert xs[-1] == expected


def test_sphere_midpoint_second_order_convergence():
    errors = [gb_mod.sphere_gauss_bonnet(n=n)[1] for n in (30, 60, 120)]
    orders = [math.log(a / b, 2) for a, b in zip(errors, errors[1:])]
    assert all(1.99 < p < 2.01 for p in orders)

def test_midpoint_sphere_matches_closed_finite_sum():
    for n in (8, 30, 60, 120):
        val, _ = gb_mod.sphere_gauss_bonnet(n=n)
        expected = 2*math.pi*(math.pi/n)/math.sin(math.pi/(2*n))
        assert math.isclose(val, expected, rel_tol=1e-12)


def test_torus_signed_integrals_not_only_cancellation():
    for R, r in ((2.0, .75), (3.0, 1.0)):
        pos, neg = gb_mod.torus_signed_curvature_integrals(R, r, n=120)
        # Exact signed region midpoint sum; its limit is +/-4*pi.
        target = 2*math.pi*(math.pi/120)/math.sin(math.pi/240)
        assert math.isclose(pos, target, rel_tol=1e-12)
        assert math.isclose(neg, -target, rel_tol=1e-12)
        assert abs(pos-4*math.pi) < 4e-4


def test_torus_figure_analytic_scale_and_render(tmp_path):
    import matplotlib
    matplotlib.use("Agg")
    art = load("06_mathematical_visualization_art/differential_geometry/curvature_art.py", "curvature_art")
    t = torus_mod.Torus(2.0, .75)
    assert art.curvature_limits(2.0, .75) == (
        t.gaussian_curvature(math.pi), t.gaussian_curvature(0.0)
    )
    output = tmp_path / "torus.png"
    art.render_torus(nu=17, nv=12, output=output)
    assert output.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")
