"""Ring-torus Gaussian curvature on a quantitative, mesh-independent scale.

Reference: https://mathworld.wolfram.com/Torus.html (equations 22–30).
R and r use a common coordinate length unit L; curvature has units L^-2.
"""

from __future__ import annotations
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm, colors


def curvature_limits(R, r):
    if not (np.isfinite(R) and np.isfinite(r) and R > r > 0):
        raise ValueError("Require finite R > r > 0.")
    return -1.0 / (r * (R - r)), 1.0 / (r * (R + r))


def render_torus(R=2.0, r=0.75, nu=240, nv=160, output="torus_curvature.png"):
    kmin, kmax = curvature_limits(R, r)
    if not (isinstance(nu, (int, np.integer)) and isinstance(nv, (int, np.integer))
            and nu >= 3 and nv >= 3):
        raise ValueError("Require at least three integer samples per axis.")
    u = np.linspace(0.0, 2.0*np.pi, nu)
    v = np.linspace(0.0, 2.0*np.pi, nv)
    U, V = np.meshgrid(u, v)
    A = R + r*np.cos(V)
    X = A*np.cos(U)
    Y = A*np.sin(U)
    Z = r*np.sin(V)
    # Colors correspond to the midpoint of each rendered parameter cell.
    vc = (v[:-1] + v[1:]) / 2
    kc = np.cos(vc) / (r * (R + r*np.cos(vc)))
    K = np.broadcast_to(kc[:, None], (nv-1, nu-1))
    norm = colors.Normalize(vmin=kmin, vmax=kmax)
    cmap = plt.get_cmap("Blues")

    fig = plt.figure(figsize=(10, 8), constrained_layout=True)
    ax = fig.add_subplot(111, projection="3d")
    ax.plot_surface(X, Y, Z, facecolors=cmap(norm(K)), rstride=1, cstride=1,
                    linewidth=0, antialiased=True, shade=False)
    ax.set_xlabel(r"$x$ [L]")
    ax.set_ylabel(r"$y$ [L]")
    ax.set_zlabel(r"$z$ [L]")
    ax.set_title(f"Ring torus: R={R:g}, r={r:g} [L]")
    ax.set_xlim(-(R+r), R+r)
    ax.set_ylim(-(R+r), R+r)
    ax.set_zlim(-r, r)
    ax.set_box_aspect((2*(R+r), 2*(R+r), 2*r))
    bar = fig.colorbar(cm.ScalarMappable(norm=norm, cmap=cmap), ax=ax,
                       shrink=0.75, ticks=[kmin, 0, kmax])
    bar.set_label(r"Gaussian curvature $K$ [L$^{-2}$]")
    fig.savefig(output, dpi=300)
    plt.close(fig)
    return output


if __name__ == "__main__":
    render_torus()
