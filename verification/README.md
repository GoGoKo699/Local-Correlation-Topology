# Reproduce the checks

Run from the repository root with Python 3.10 or newer.

```bash
python -m pip install -r verification/requirements.txt
python verification/run_all.py
```

The verifier recovers winding `0, +1, -1, +2` on flat symbols and `+1` on a dispersive chain. It rejects four invalid certificates. It also reproduces the exact-data finite-ring obstruction for `R=1,…,12` and the two-dimensional shorter-radius Chern obstruction for `R=1,…,8` numerically. The obstruction checks use floating-point roots, Fourier transforms, and plaquette phases to illustrate the analytical examples in the science files.

## Gap-conditioned finite rings

The uniform-grid diagnostics check the visible and invisible Fourier
parts for odd and even system sizes, including the endpoint where the
invisible part is a single sine. An example at $`N=7R/2`$ checks that
two valid parents fit inside the positive separation tolerance with
the certified winding. The obstruction diagnostics check the two
different windings and phase agreement of the $`3R`$ alias at
$`g=1/7`$ and a dilated near-threshold example. Sampling a dense
momentum grid illustrates the gap bounds. The analytical
[proof and examples](../science/finite-ring.md#a-robust-separation-on-the-uniform-ring)
provide the continuum guarantees.

## Scalar decoder

The input is the chiral phase moment map indexed by every integer from `-R` to `R`. The convention is the coefficient of $`e^{irk}`$ in the symbol $`u(k)=q(k)/|q(k)|`$. If starting from the occupied covariance, convert its off-diagonal entry as explained in the [scalar model](../science/finite-ring.md).

`fit_moments` takes these moments, the radius, the Lipschitz limit $`K=RJ/\Delta`$, and the number of mesh vertices. It searches for a piecewise-linear function using an inscribed polygon approximation to the disk and to the permitted adjacent-vertex differences. For vertices $`v_j`$ on a uniform periodic mesh of size $`M`$, the moment map used in the linear program is the exact integral of the interpolation,

```math
V_r=\left(\frac{\sin(\pi r/M)}{\pi r/M}\right)^2
\frac1M\sum_{j=0}^{M-1}v_j\exp(-2\pi i rj/M).
```

The factor in parentheses is one at $`r=0`$. It is the Fourier transform of a periodic hat basis function. The linear program evaluates the map numerically and returns only a candidate.

`certify_winding` checks that candidate independently. It treats the binary64 coordinates and moment values as exact rationals. It checks disk and slope constraints by squared lengths and bounds the Fourier residual with rational Taylor remainders and rational bounds for $`\pi`$. Finally, it computes the polygon winding by exact signed ray crossings. If $`\eta`$ bounds the complex error in each supplied moment and $`\rho`$ bounds the fitted residual, the sufficient condition is

```math
J(\eta+\rho)\lt \frac{\Delta}{32\pi K}.
```

The total threshold comes from the [scalar energy inequality](../science/finite-ring.md#infinite-line). A certificate is conditional on the Hamiltonian and input-error promises. A failed certificate indicates that this candidate did not meet the sufficient condition. Increasing mesh resolution or the number of polygon sides may help when the input error allows it.

```python
from verification.decoder import certify_winding, fit_moments

moments = {-1: 0j, 0: 0j, 1: 1 + 0j}
vertices = fit_moments(moments, radius=1, slope_bound=1, mesh_size=96)
result = certify_winding(vertices, moments, radius=1, budget=1, gap=1, data_error=0)
print(result.winding)
```

The matrix-valued fit in the theory is a semidefinite program. This suite implements the scalar fit and exercises the two-dimensional converse examples.
