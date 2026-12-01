# Mathematics Research Ecosystem — From Mathematical Foundations to Computational Engineering Research

## Scientific abstract

**Scope and maturity:** Mathematical and computational engineering · evolving research platform.

The Mathematics Research Ecosystem provides a unified foundation for learning, deriving, implementing, verifying, and applying mathematics to scientific and engineering problems. Its twelve modules connect mathematical theory, computational methods, reproducible experiments, scientific visualization, and research development.

The long-term objective is to develop rigorous mathematical models and computational methods for interconnected physical systems, with applications to sustainable and resilient engineering. Differential geometry is the first integrated demonstrator, not the boundary of the ecosystem.

## Mathematical and computational research scope

| Research domain | Scientific purpose |
|---|---|
| Mathematical foundations | Linear algebra, real analysis, calculus, discrete mathematics, topology, probability and statistics |
| Dynamical systems and mathematical modeling | Ordinary and partial differential equations, stability, conservation laws, and interconnected system dynamics |
| Numerical analysis and scientific computing | Discretization, numerical linear algebra, integration, convergence, error analysis, and reproducibility |
| Inverse problems, statistical inference, and uncertainty quantification | Identifiability, parameter estimation, observation models, stochastic processes, and uncertainty propagation |
| Optimization, control, and physics-informed learning | Constrained decisions, dynamical control, viability, and integration of physical structure with data-driven methods |
| Differential and Riemannian geometry | Metrics, connections, curvature, geodesics, and justified geometric representations |
| Mathematical physics and engineering applications | Transfer mathematical structures to physical models and test their relevance to engineering decisions |

These domains define the **research programme**, not a claim that every method has already been implemented or mastered. The [mathematics mastery roadmap](05_mathematical_skills_development/MASTER_MATHEMATICS_ROADMAP.md) governs competency development. Differential geometry remains the first integrated benchmark. The core mathematics programme adds explicitly bounded synthetic reference problems across the broader research scope. Further development requires independent sources, mathematical specifications, and appropriate verification evidence.

**Research boundary:** Mathematical correctness, numerical verification, and empirical validation remain distinct. Neither a successful benchmark nor a conceptual engineering example establishes real-world predictive validity.

<p align="center">
  <img src="assets/mathematics-ecosystem-v4.svg" width="100%" alt="Adaptive Mathematics Research Ecosystem architecture" />
</p>

This repository is the executable bootstrap and integration reference for the Dossiya-SE Mathematics Research Ecosystem.

It is organized as a monorepo prototype with twelve bounded modules. Each module has a distinct research responsibility and an internal contract designed to remain stable if the module is later separated into its own repository.

The top visual is a single adaptive SVG: it preserves mathematical content and evidence status while switching contrast and semantic color tokens with the viewer's light/dark system preference.

### Deterministic structural-reveal animation

<p align="center">
  <img src="assets/animations/mathematics-ecosystem-flow-v1.gif" width="100%" alt="Deterministic structural reveal of the twelve-module Mathematics Research Ecosystem" />
</p>

**Motion variable:** `τ_ui` (presentation order only). The animation reveals the twelve research modules in their governed sequence. It does **not** represent physical time, learning speed, importance, causal strength, or empirical evidence. The adaptive SVG above remains the authoritative static architecture.


## Scientific pipeline

$$
\text{Learn} \rightarrow \text{Define} \rightarrow \text{Derive} \rightarrow \text{Model} \rightarrow \text{Implement} \rightarrow \text{Visualize} \rightarrow \text{Verify} \rightarrow \text{Reproduce} \rightarrow \text{Apply} \rightarrow \text{Research}
$$

## Modules

| Module | Unique scientific responsibility | Technical entry point |
|---|---|---|
| [Mathematical foundations](01_mathematics_foundations/README.md) | Define mathematical objects, domains, assumptions, and derivations. | [Existing entry point](01_mathematics_foundations/differential_geometry/README.md) |
| [Mathematical models](02_mathematical_models/README.md) | Specify equations, parameters, state spaces, and admissible constraints. | [Existing entry point](02_mathematical_models/manifold_viability/README.md) |
| [Mathematical examples](03_mathematical_examples/README.md) | Provide worked and executable examples separate from proof and verification. | [Existing entry point](03_mathematical_examples/differential_geometry/torus_geometry.py) |
| [Mathematical reproductions](04_mathematical_reproductions/README.md) | Compare independent computations with source or analytical reference results. | [Existing entry point](04_mathematical_reproductions/gauss_bonnet/README.md) |
| [Mathematical skills development](05_mathematical_skills_development/README.md) | Track competency and prerequisites without inferring mastery from exposure. | [Existing entry point](05_mathematical_skills_development/MASTER_MATHEMATICS_ROADMAP.md) |
| [Mathematical visualization and art](06_mathematical_visualization_art/README.md) | Communicate declared mathematical objects without upgrading evidence status. | [Existing entry point](06_mathematical_visualization_art/PROFILE_PRESENTATION_BRIDGE_V3.md) |
| [Mathematical computing](07_mathematical_computing/README.md) | Implement reproducible numerical and symbolic algorithms. | [Existing entry point](07_mathematical_computing/README.md) |
| [Mathematical verification](08_mathematical_verification/README.md) | Check independent reference values, convergence, constraints, and invariants. | [Existing entry point](08_mathematical_verification/README.md) |
| [Mathematical physics](09_mathematical_physics/README.md) | Derive physical interpretations only from stated governing assumptions. | [Existing entry point](09_mathematical_physics/geometric_mechanics/README.md) |
| [Mathematical engineering applications](10_mathematical_engineering_applications/README.md) | Translate mathematical models into explicitly bounded engineering questions. | [Existing entry point](10_mathematical_engineering_applications/infrastructure_viability/README.md) |
| [Mathematics literature atlas](11_mathematics_literature_atlas/README.md) | Record source provenance and distinguish derivations from extensions. | [Existing entry point](11_mathematics_literature_atlas/PROVENANCE.md) |
| [Mathematics research laboratory](12_mathematics_research_lab/README.md) | Register experiments, falsification criteria, and open research questions. | [Existing entry point](12_mathematics_research_lab/EXPERIMENTS.md) |

## Core mathematics benchmark programme — V1

[Benchmark specifications and limitations](12_mathematics_research_lab/CORE_BENCHMARK_PROGRAMME.md) · [Executable reference implementation](07_mathematical_computing/python/core_benchmarks.py) · [Verification tests](08_mathematical_verification/tests/test_core_benchmarks.py)

The programme adds eight synthetic benchmark families: SVD and conditioning; Lyapunov stability; numerical ODE convergence and conservation; inverse-problem identifiability; Gaussian inference and filtering; uncertainty propagation; constrained optimization and control; and physics-constrained estimation. They share transparent reference solutions and explicit assumptions. These are verification fixtures, not thesis results, personal mastery claims, trained PINNs, or empirical validation. CI status must be read from the actual commit checks.

## Primary differential-geometry foundation

The user-supplied book by **Taha Sochi, _Introduction to Differential Geometry of Space Curves and Surfaces_** (preface dated March 2017) is registered as source ID:

`SOCHI-DG-2017-UPLOADED`

It is used as a primary foundation for **curve/surface differential geometry**, not as a universal source for all mathematics, physics, or engineering. The source itself states that its preliminary mathematical background is not comprehensive.

### High-rigor source audit V2

The V2 source layer adds binary provenance for the current upload, a wider equation registry, explicit extraction/verification states, chapter-to-module coverage control, and a unique-purpose source artifact for every module:

- `sources/sochi_2017/SOURCE_AUDIT_V2.md`
- `sources/sochi_2017/source_manifest_v2.json`
- `sources/sochi_2017/equation_registry_v2.json`
- `sources/sochi_2017/COVERAGE_MATRIX_V2.md`
- `01_mathematics_foundations/sources/SOCHI_2017_UNIQUE_PURPOSE_V2.md`
- `02_mathematical_models/sources/SOCHI_2017_UNIQUE_PURPOSE_V2.md`
- `03_mathematical_examples/sources/SOCHI_2017_UNIQUE_PURPOSE_V2.md`
- `04_mathematical_reproductions/sources/SOCHI_2017_UNIQUE_PURPOSE_V2.md`
- `05_mathematical_skills_development/sources/SOCHI_2017_UNIQUE_PURPOSE_V2.md`
- `06_mathematical_visualization_art/sources/SOCHI_2017_UNIQUE_PURPOSE_V2.md`
- `07_mathematical_computing/sources/SOCHI_2017_UNIQUE_PURPOSE_V2.md`
- `08_mathematical_verification/sources/SOCHI_2017_UNIQUE_PURPOSE_V2.md`
- `09_mathematical_physics/sources/SOCHI_2017_UNIQUE_PURPOSE_V2.md`
- `10_mathematical_engineering_applications/sources/SOCHI_2017_UNIQUE_PURPOSE_V2.md`
- `11_mathematics_literature_atlas/sources/SOCHI_2017_UNIQUE_PURPOSE_V2.md`
- `12_mathematics_research_lab/sources/SOCHI_2017_UNIQUE_PURPOSE_V2.md`

The V2 rule is that the same source equation may enter several modules only when its **role changes**. Example: Gaussian curvature may be a canonical identity in Foundations, an observable in Models, a target in Reproductions, an oracle in Verification, and a scalar field in Visualization. The surrounding module artifact must remain purpose-specific rather than copied.

The legacy V1 extraction controls remain preserved in:

- `sources/sochi_2017/EXTRACTION_PROTOCOL.md`
- `sources/sochi_2017/source_manifest.json`

## Profile mathematical presentation integration V3

The Mathematics Research Ecosystem is now explicitly connected to the profile-wide professional mathematical presentation system maintained in `Dossiya-SE/Dossiya-SE`.

Two module-specific integration documents preserve unique responsibilities:

- `06_mathematical_visualization_art/PROFILE_PRESENTATION_BRIDGE_V3.md` — how verified/source-defined mathematical objects may be transformed into visual objects without changing their epistemic status;
- `11_mathematics_literature_atlas/PROFILE_FORMULA_PROVENANCE_V3.md` — how displayed formulas are classified by source/project provenance and evidence type.

The profile-wide evidence-state vocabulary is:

```text
[S] source-grounded
[D] derived
[M] model
[C] computed
[V] verified
[E] empirical
[H] hypothesis
[T] engineering/design target
```

This creates the profile-level invariant

```math
\boxed{
\text{mathematical/source status before visualization}
=
\text{mathematical/source status after visualization}
}
```

unless new verification or empirical evidence is explicitly added.

The V3 integration also freezes the distinction

```text
source differential geometry
≠ geometric metaphor
≠ formally defined research manifold
```

so curvature, geodesic, metric, or manifold language cannot be transferred into infrastructure research merely because a visual resembles a geometric surface.

## Computing evidence stack

`07_mathematical_computing/COMPUTING_TOOLCHAIN.md` defines scientific roles and in-text scholarly/software citations for the principal computing systems used in the ecosystem, including NumPy, SciPy, SymPy, Matplotlib, PyVista/VTK, Julia, DifferentialEquations.jl, Manifolds.jl, SageMath, and Lean/mathlib. Specialized roles are also defined for Wolfram Language/Mathematica, MATLAB, LaTeX/TikZ, Asymptote, Blender, GLSL, Manim, C/C++, and CUDA.

The core rule is dual provenance:

$$
\boxed{\text{mathematical source citation} + \text{software citation}}
$$

for computational research outputs.

## First integrated demonstrator — differential geometry

Version 1 uses differential geometry as the first common thread across all twelve modules. It demonstrates the research architecture without restricting the future mathematical scope:

- parametric surfaces and Riemannian metrics;
- Christoffel symbols and geodesics;
- Frenet–Serret frames;
- Gaussian curvature and Gauss–Bonnet checks;
- numerical simulation and symbolic verification;
- mathematical-art rendering;
- a coupled infrastructure viability example.

The Sochi V2 foundation adds broader source-grounded parameterizations, metric/shape compatibility controls, exercise-linked skill progression, reproduction targets, tensor-differentiation and Laplace-Beltrami oracles, and strict mathematics-to-physics/engineering evidence boundaries.

## Rigor contract

Every stable mathematical artifact should state: definition, domain, assumptions, derivation or provenance, units where applicable, implementation, tests, limitations, and references.

Source-grounded artifacts must additionally preserve section/page/equation or exercise anchors and explicitly distinguish **source mathematics** from **new applications or research hypotheses**.

Profile-facing artifacts must additionally preserve their V3 evidence-state label, visual semantics, and formula provenance class.

See `GOVERNANCE.md`, `ARCHITECTURE.md`, `examples/FLAGSHIP_DEMONSTRATOR.md`, `sources/sochi_2017/EXTRACTION_PROTOCOL.md`, `sources/sochi_2017/SOURCE_AUDIT_V2.md`, `06_mathematical_visualization_art/PROFILE_PRESENTATION_BRIDGE_V3.md`, and `11_mathematics_literature_atlas/PROFILE_FORMULA_PROVENANCE_V3.md`.
