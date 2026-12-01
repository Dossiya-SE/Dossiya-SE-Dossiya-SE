"""Dimensionless synthetic verification fixtures; no empirical data or trained PINN."""
from __future__ import annotations
import json
import numpy as np


def svd_benchmark():
    # Orthogonal directions with known singular values.
    a = np.diag([4.0, 1.0, 0.01])
    u, s, vh = np.linalg.svd(a)
    b = np.array([4., 2., .03])
    x = vh.T @ ((u.T @ b) / s)
    return {"singular_values": s.tolist(), "condition": float(s[0]/s[-1]),
            "reconstruction_error": float(np.linalg.norm(a-(u*s)@vh)),
            "solution": x.tolist(), "residual": float(np.linalg.norm(a@x-b))}


def lyapunov_benchmark():
    a = np.array([[-2., 1.], [1., -2.]])
    # V=||x||^2/2; dot V=x^T A x <= -||x||^2.
    return {"eigenvalues": np.linalg.eigvalsh(a).tolist(),
            "certificate_max_eigenvalue": float(np.linalg.eigvalsh(a+a.T)[-1])}


def _cn(a, x, n, end=1.):
    if n < 1:
        raise ValueError("n must be positive")
    h = end/n
    i = np.eye(len(x))
    for _ in range(n):
        x = np.linalg.solve(i-h*a/2, (i+h*a/2)@x)
    return x


def ode_benchmark():
    a = np.array([[-2., 1.], [1., -2.]])
    x = np.array([1., 0.])
    exact = np.array([np.exp(-1)+np.exp(-3), np.exp(-1)-np.exp(-3)])/2
    ns = [16,32,64,128]
    errors = [float(np.linalg.norm(_cn(a,x,n)-exact)) for n in ns]
    orders = np.log2(np.array(errors[:-1])/errors[1:]).tolist()
    exchange = np.array([[-1.,1.],[1.,-1.]])
    final = _cn(exchange,x,128)
    return {"steps": ns, "errors": errors, "orders": orders,
            "conservation_error": float(abs(final.sum()-x.sum()))}


def inverse_benchmark():
    # y(t)=exp(-kt/C); sensitivity in (k,C) has rank one.
    t = np.linspace(.1,2,20)
    k, cap = 2., 4.
    y = np.exp(-k*t/cap)
    j = np.column_stack((-t*y/cap, t*y*k/cap**2))
    s = np.linalg.svd(j,compute_uv=False)
    tol = max(j.shape)*np.finfo(float).eps*s[0]
    return {"rank": int(np.sum(s>tol)), "singular_values": s.tolist(),
            "rank_tolerance": float(tol),
            "scaling_error": float(np.max(np.abs(y-np.exp(-(3*k)*t/(3*cap))))),
            "effective_rate": float(-np.dot(t,np.log(y))/np.dot(t,t))}


def inference_benchmark():
    # Scalar static state: prior N(0,1), y=theta+N(0,1), y=[1,3].
    mean, var = 0., 1.
    for y in (1.,3.):
        gain = var/(var+1.)
        mean += gain*(y-mean)
        var *= 1.-gain
    return {"posterior_mean": mean, "posterior_variance": var}


def uq_benchmark(seed=20261201,n=100000):
    # Y=2X+1, X~N(0,1): E[Y]=1, Var[Y]=4.
    if n < 2:
        raise ValueError("n must be at least two")
    y = 2*np.random.default_rng(seed).standard_normal(n)+1
    mean = float(y.mean())
    variance = float(y.var(ddof=1))
    return {"seed":seed,"samples":n,"mean":mean,"variance":variance,
            "mean_standard_error": 2/np.sqrt(n),
            "variance_standard_error": float(4*np.sqrt(2/(n-1)))}


def control_benchmark():
    # Min (x+u)^2+u^2, x=2, -0.75 <= u <= 0.75.
    x, limit = 2., .75
    u = float(np.clip(-x/2,-limit,limit))
    grid = np.linspace(-limit,limit,1001)
    cost = (x+u)**2+u*u
    grad = 2*x+4*u
    return {"control":u,"cost":cost,"grid_min":float(np.min((x+grid)**2+grid**2)),
            "lower_bound_kkt_multiplier":grad,"constraint_violation":max(0.,abs(u)-limit)}


def physics_estimation_benchmark():
    # Discrete model z1=0.5*z0; noisy observation y=[2,0].
    # Hard constraint via parameterization z=[a,0.5a], LS objective.
    y = np.array([2.,0.])
    h = np.array([1.,.5])
    z = h*(h@y)/(h@h)
    return {"estimate":z.tolist(),"physics_residual":float(abs(z[1]-.5*z[0])),
            "normal_equation_residual":float(abs(h@(z-y))),
            "data_squared_error":float(np.sum((z-y)**2))}


def run():
    return {"svd":svd_benchmark(),"stability":lyapunov_benchmark(),
            "ode":ode_benchmark(),"inverse":inverse_benchmark(),
            "inference":inference_benchmark(),"uq":uq_benchmark(),
            "control":control_benchmark(),"physics_estimation":physics_estimation_benchmark()}


if __name__ == "__main__":
    print(json.dumps(run(),indent=2,allow_nan=False))
