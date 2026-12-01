# Core mathematics benchmark programme — CMB-001

**Status:** proposed benchmark implementation; execution evidence belongs to CI for the exact commit.  
**Scope:** synthetic dimensionless reference problems, not empirical data, thesis results, independent reproduction, or personal mastery.

## Scientific contract

All parameters below are newly chosen for transparency. Use NumPy float64 arithmetic, deterministic input and the stated seed for sampling. No external dataset is required. Mathematical reference answers are derived here; software attribution: Harris et al. (2020), *Array programming with NumPy*, DOI [10.1038/s41586-020-2649-2](https://doi.org/10.1038/s41586-020-2649-2). Existing repository governance and source provenance remain authoritative.

| ID | Domain | Model and independent oracle | Acceptance criterion |
|---|---|---|---|
| CMB-01 | Linear algebra | Diagonal A=(4,1,0.01); singular values are absolute diagonal entries; condition 400; b=(4,2,0.03) gives x=(1,2,3). | Reconstruction and equation residual <1e-12; condition error <1e-10 |
| CMB-02 | Dynamics | A=[[-2,1],[1,-2]], eigenvalues -3,-1; V=xᵀx/2 gives dV/dt=xᵀAx≤-‖x‖². | Eigenvalues and symmetric certificate checked to 1e-12 |
| CMB-03 | Numerical ODE | Crank–Nicolson at T=1; exact x=(e⁻¹+e⁻³,e⁻¹−e⁻³)/2 for x(0)=(1,0); insulated exchange has zero column sums. | Observed refinement order 1.95–2.05; final L2 error <1e-4; sum residual <1e-12 |
| CMB-04 | Inverse problem | y=exp(-kt/C), k=2,C=4; common rescaling preserves y and sensitivity columns are proportional; rate 0.5. | Numerical rank 1 using max(shape)·epsilon·largest singular value; rescaling residual <1e-14; rate error <1e-12 |
| CMB-05 | Gaussian inference | Prior N(0,1); independent unit-variance observations 1,3; posterior precision 3, information 4. | Sequential scalar static-state Gaussian update equals mean 4/3 and variance 1/3 within 1e-12 |
| CMB-06 | UQ | X~N(0,1), Y=2X+1; analytical mean 1, variance 4; n=100000, seed 20261201. | Both moment estimates within five analytical sampling standard errors; deterministic seed rerun |
| CMB-07 | Optimization/control | Minimize (2+u)²+u² on [-0.75,0.75]; strict convexity gives u=-0.75, cost 2.125; lower-bound KKT multiplier 1. | Feasible optimum, KKT multiplier and grid comparison within 1e-12 |
| CMB-08 | Physics-constrained estimation | Minimize ‖z-y‖² with z1=0.5z0, y=(2,0); z=(1,0.5)a, a=(hᵀy)/(hᵀh)=1.6. | z=(1.6,0.8), data squared error 0.8, constraint and normal-equation residual <1e-12 |

## Reproduction

From repository root, using the existing requirements and Python >=3.11:

```bash
python 07_mathematical_computing/python/core_benchmarks.py
python -m pytest 08_mathematical_verification/tests/test_core_benchmarks.py
python -m pytest
python scripts/audit_repository.py
python scripts/validate_visual_contract.py
```

The reference implementation emits JSON; no fixed output is asserted without execution. The eight tests are narrow verification gates, not evidence of general algorithm robustness. The Monte Carlo threshold is a deterministic regression criterion based on analytical sampling variability, not a guarantee or empirical confidence assessment. The Gaussian update is a static scalar special case, not a general Kalman filter. The control example is one-step, not optimal control over a horizon. The constrained estimator is a linear least-squares fixture, not a PINN. SVD uses a diagonal benchmark, not a comprehensive conditioning study. The ODE experiment is not a PDE benchmark. No new visualization or independent cross-language verification is claimed.

## Next research gates

Extend each family independently: non-diagonal and near-rank-deficient matrices; nonlinear stability; manufactured PDE solutions; practical identifiability with noise; dynamic filtering; correlated uncertainty; multi-period control; physics-informed learning with independent test data. Require source review, predeclared metrics, negative controls, convergence/sensitivity evidence, and explicit validity domains before promotion.
