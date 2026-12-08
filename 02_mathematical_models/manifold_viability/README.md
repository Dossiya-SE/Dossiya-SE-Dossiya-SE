# Manifold-constrained viability model

Let $x(t)\in\mathcal M$ denote infrastructure state and let

$$
\dot x = f(x,z,\xi,u,t)
$$

with interface state $z$, climate forcing $\xi$, and control $u$. The vector field must be tangent to $\mathcal M$ at each admissible state; a viable trajectory is not guaranteed to exist.

Define the sustainable-equitable viable set

$$
\mathcal V=\{x\in\mathcal M:\;c_j(x)\ge 0,\ j=1,\dots,m\}.
$$

A trajectory is viable on $[0,T]$ when

$$
x(t)\in\mathcal V,\qquad \forall t\in[0,T].
$$

If a Riemannian metric $g(x)$ represents state-dependent transition cost, a recovery path can be scored by

$$
\mathcal L[\gamma]=\int_0^T
\sqrt{\dot\gamma(t)^\top g(\gamma(t))\dot\gamma(t)}\,dt.
$$

The metric must be positive definite on tangent vectors and justified by model quantities. The functional measures Riemannian path length, not necessarily physical recovery cost. Equating length minimization with a service-recovery optimum requires a separately justified objective and admissible dynamics. This is a proposed formulation, not an empirically validated model.
