# Reproduction: Gauss--Bonnet on sphere and torus

Target identity for a closed orientable surface $S$:

$$
\int_S K\,dA=2\pi\chi(S).
$$

Benchmarks:

- unit sphere: $K=1$, area $4\pi$, $\chi=2$, so integral $=4\pi$;
- standard torus: $\chi=0$, so integral $=0$.

`verify.py` evaluates both integrals numerically without inserting the expected values into the integrands. The numerical error is reported against the topological target.

For a ring torus with $R>r>0$, the metric gives $dA=r(R+r\cos v)\,du\,dv$ and $K=\cos v/[r(R+r\cos v)]$. Thus $K\,dA=\cos v\,du\,dv$. The positive and negative regions integrate to $+4\pi$ and $-4\pi$. Their cancellation alone does not validate pointwise curvature. The signed-region regression checks both contributions against their separate analytical targets. For the sphere, the finite midpoint sum is $2\pi(\pi/n)/\sin(\pi/(2n))$; the independent oracle verifies the discretized integral, not merely its limit.

References: [Torus, equations 22–30](https://mathworld.wolfram.com/Torus.html); [Gauss–Bonnet, equation 2](https://mathworld.wolfram.com/Gauss-BonnetFormula.html). These are analytical verification fixtures, not empirical validation.
