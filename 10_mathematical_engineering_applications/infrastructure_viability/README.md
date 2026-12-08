# Coupled infrastructure viability demonstrator

State:

$$
x(t)=[P,W,T,SW]^\top
$$

where each component is normalized service availability.

Reference dynamics:

$$
\dot x=A(t)x+b-u_{\mathrm{loss}}(t),
$$

with negative diagonal recovery/damping terms, positive cross-sector support terms, and hazard losses.

The model is a synthetic four-sector demonstrator, not a calibrated empirical model. The reference integration uses RK4 and shortens the final step when necessary to reach the prescribed horizon.

The reference viable set is

$$
\mathcal V=\{x:\min_i x_i\ge 0.35,\;\bar x\ge0.55\}.
$$

Both thresholds are illustrative. The reported fraction of sampled states in the set is neither a continuous-time viability certificate nor a time-weighted fraction when steps differ. Establishing viability requires satisfaction along the entire trajectory, with admissible controls where control is part of the model.
