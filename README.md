# Mathematics Research Ecosystem — From Mathematical Foundations to Computational Engineering Research

A research platform for mathematical derivation, numerical implementation, verification and engineering applications. Differential geometry is the first integrated demonstrator; the programme also covers dynamical systems, numerical analysis, inverse problems, uncertainty, optimization and control.

## Mathematical experiments

The differential-geometry demonstrator covers parametric surfaces, Riemannian metrics, Christoffel symbols, geodesics, Frenet–Serret frames, Gaussian curvature and Gauss–Bonnet checks. The infrastructure viability example is conceptual, not a calibrated physical model.

The [core benchmark programme](12_mathematics_research_lab/CORE_BENCHMARK_PROGRAMME.md) specifies eight synthetic reference families:

- SVD and conditioning.
- Lyapunov stability.
- ODE convergence and conservation.
- Inverse-problem identifiability.
- Gaussian inference and filtering.
- Uncertainty propagation.
- Constrained optimization and control.
- Physics-constrained estimation.

[Reference implementation](07_mathematical_computing/python/core_benchmarks.py) · [Verification tests](08_mathematical_verification/tests/test_core_benchmarks.py).

These fixtures are not thesis results, empirical validation or evidence of trained physics-informed neural networks. Check current commit CI for execution status.

## Modules

| Module | Purpose |
|---|---|
| [Foundations](01_mathematics_foundations/README.md) | Definitions and derivations |
| [Models](02_mathematical_models/README.md) | Equations, assumptions and constraints |
| [Examples](03_mathematical_examples/README.md) | Worked computations |
| [Reproductions](04_mathematical_reproductions/README.md) | Reference-result comparison |
| [Skills](05_mathematical_skills_development/README.md) | Mathematical study |
| [Visualization](06_mathematical_visualization_art/README.md) | Mathematical graphics |
| [Computing](07_mathematical_computing/README.md) | Numerical and symbolic algorithms |
| [Verification](08_mathematical_verification/README.md) | Error, convergence and invariants |
| [Mathematical physics](09_mathematical_physics/README.md) | Physical interpretation |
| [Engineering](10_mathematical_engineering_applications/README.md) | Bounded applications |
| [Literature](11_mathematics_literature_atlas/README.md) | Source provenance |
| [Laboratory](12_mathematics_research_lab/README.md) | Experiments and open questions |

## Sources and reproducibility

Taha Sochi's *Introduction to Differential Geometry of Space Curves and Surfaces* (preface, March 2017) is a registered curve-and-surface geometry source, not a foundation for all research domains.

- [Source audit](sources/sochi_2017/SOURCE_AUDIT_V2.md), [equation registry](sources/sochi_2017/equation_registry_v2.json) and [coverage matrix](sources/sochi_2017/COVERAGE_MATRIX_V2.md).
- [Computing toolchain](07_mathematical_computing/COMPUTING_TOOLCHAIN.md) and [mathematics roadmap](05_mathematical_skills_development/MASTER_MATHEMATICS_ROADMAP.md).
- [Flagship demonstrator](examples/FLAGSHIP_DEMONSTRATOR.md), [architecture](ARCHITECTURE.md) and [research standards](GOVERNANCE.md).
- [Figure provenance](06_mathematical_visualization_art/PROFILE_PRESENTATION_BRIDGE_V3.md) and [formula provenance](11_mathematics_literature_atlas/PROFILE_FORMULA_PROVENANCE_V3.md).

Mathematical correctness, numerical verification and empirical validation are distinct. A geometric representation does not by itself establish a physically meaningful metric or resilience measure.
