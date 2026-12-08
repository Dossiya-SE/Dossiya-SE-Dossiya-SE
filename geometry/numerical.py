"""Independent numerical checks for local-coordinate geometry."""
from __future__ import annotations

from collections.abc import Callable, Sequence

import numpy as np


def finite_difference_christoffel(
    metric_function: Callable[[np.ndarray], np.ndarray],
    point: Sequence[float],
    *,
    step: float = 1e-6,
) -> np.ndarray:
    """Approximate Levi-Civita coefficients by central metric differences.

    This function intentionally does not call the symbolic implementation.
    It provides a numerically independent derivative path for benchmark
    comparisons. ``metric_function(point)`` must return a symmetric ``n x n``
    positive-definite matrix in the neighborhood sampled by the stencil.
    """
    x = np.asarray(point, dtype=float)
    n = x.size
    if x.ndim != 1 or n == 0 or not np.all(np.isfinite(x)):
        raise ValueError("point must be a finite nonempty coordinate vector")
    if not np.isfinite(step) or step <= 0:
        raise ValueError("step must be finite and positive")

    def checked_metric(q: np.ndarray) -> np.ndarray:
        g = np.asarray(metric_function(q), dtype=float)
        if g.shape != (n, n) or not np.all(np.isfinite(g)):
            raise ValueError("metric_function must return a finite n x n matrix")
        if not np.allclose(g, g.T, rtol=0.0, atol=0.0):
            raise ValueError("metric_function must return a symmetric matrix")
        try:
            np.linalg.cholesky(g)
        except np.linalg.LinAlgError as exc:
            raise ValueError("metric_function must return a positive-definite matrix at every stencil point") from exc
        return g

    g_inv = np.linalg.inv(checked_metric(x))
    dg = np.empty((n, n, n), dtype=float)
    for d in range(n):
        shift = np.zeros(n)
        shift[d] = step
        if not np.all(np.isfinite(x + shift)) or not np.all(np.isfinite(x - shift)):
            raise ValueError("stencil coordinates must be finite")
        if x[d] + step == x[d] or x[d] - step == x[d]:
            raise ValueError("step is not representable at the supplied coordinate")
        gp = checked_metric(x + shift)
        gm = checked_metric(x - shift)
        dg[d] = (gp - gm) / (2.0 * step)
    gamma = np.zeros((n, n, n), dtype=float)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                gamma[k, i, j] = 0.5 * sum(
                    g_inv[k, ell] * (dg[i, j, ell] + dg[j, i, ell] - dg[ell, i, j])
                    for ell in range(n)
                )
    return gamma
