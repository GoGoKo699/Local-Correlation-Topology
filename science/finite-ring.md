# Scalar winding on a line and a finite ring

Fix the sublattice labels, unit-cell convention and momentum orientation. A scalar chiral Hamiltonian with occupied negative-energy band has the form

```math
H(k)=
\begin{pmatrix}
0 & q(k)\\ \overline{q(k)} & 0
\end{pmatrix},\qquad
q(k)=\sum_{r=-R}^R q_r e^{irk},\qquad
\sum_r |q_r|\le J,\qquad |q(k)|\ge\Delta>0 .
```

Write $`u=q/|q|`$. The off-diagonal entry of the occupied projector is $`P_{AB}=-u/2`$. Consequently phase moments through order $`R`$ are the corresponding measured covariance entries with a factor $`-2`$. We use accuracy of phase moments in all bounds below. The signed invariant is the degree of $`u`$ in this convention.

## Infinite line

Let $`\mu(dk)=dk/(2\pi)`$ and $`u_r=\int e^{-irk}u(k)d\mu(k)`$. The function $`u`$ is Lipschitz with constant $`K=RJ/\Delta`$, since differentiating normalization removes the radial component of $`q'`$ and divides its remaining component by $`|q|`$. Let $`v`$ be any contraction-valued circle function with $`|v(k)|\le1`$. The scalar energy bound is

```math
\frac{\Delta}{2}\int |u-v|^2\,d\mu
\ \le\ \int |q|(1-\operatorname{Re}(\bar u v))\,d\mu
\ =\ \operatorname{Re}\sum_{r=-R}^R\bar q_r(u_r-v_r)
\ \le\ J\max_{|r|\le R}|u_r-v_r|.
```

The first step uses $`1-\operatorname{Re}(\bar u v)=(|u-v|^2+1-|v|^2)/2`$.

Suppose the data $`\widehat u_r`$ have errors at most $`\eta`$. Choose a periodic mesh with spacing $`h\le\eta/K`$. Fit vertices in the complex unit disk by constraining their adjacent differences to have modulus at most $`Kh`$. Require the exact Fourier moments of the periodic piecewise-linear interpolation $`v`$ to satisfy $`|v_r-\widehat u_r|\le2\eta`$. Each condition is a second-order cone constraint. The interpolation of the true $`u`$ meets the constraints, since its interpolation error is at most $`Kh`$, and the interpolant of any feasible solution remains in the disk with Lipschitz constant $`K`$.

If the uniform discrepancy reached $`1`$, then $`|u-v|\ge1/2`$ on the arc of radius $`1/(4K)`$ about a point of discrepancy. The energy inequality would require $`3J\eta\ge\Delta/(32\pi K)`$. Therefore

```math
\eta<\frac{\Delta}{96\pi JK}
=\frac{(\Delta/J)^2}{96\pi R}
```

guarantees that every feasible $`v`$ is pointwise less than $`1`$ from $`u`$. Their straight-line homotopy avoids zero. Compute the winding of $`v`$ by summing the continuously chosen argument changes along its polygon edges. The [verification suite](../verification/README.md) includes a finite-mesh decoder. A sufficient count from separate assignment of bounded two-mode quadratures is $`O(R\eta^{-2}\log(R/\alpha))`$ independent preparations at confidence $`1-\alpha`$.

For any strictly shorter region, the two flat dimers $`q(k)=J e^{\pm iR k}`$ have winding $`\pm R`$ and identical one-region reduced states. In both models the only off-diagonal real-space covariance at nonzero separation connects cells separated by $`R`$. Thus all restricted covariances on cell intervals of diameter less than $`R`$ agree. Wick's rule gives the equality of reduced Gaussian states. This is the same one-region-per-copy observation model as in the [two-dimensional theorem](theory.md).

## Exact identification from finite samples

Let $`k_1,\ldots,k_N`$ be distinct momenta on the circle. On a uniform ring they are its allowed lattice momenta. The general distinct-node statement concerns this sampled ground-state model. Its phase moments are

```math
m_r=\frac1N\sum_{j=1}^N e^{-ir k_j}u(k_j),\qquad |r|\le R .
```

**At least $`4R`$ samples suffice for exact identification.** Suppose $`p,q`$ are continuum-gapped Laurent polynomials of hopping range at most $`R`$ whose sampled moments agree, and use phases $`v=p/|p|`$ and $`u=q/|q|`$. The same energy identity with the discrete measure forces $`v(k_j)=u(k_j)`$ at each sample. Consider the real trigonometric polynomial

```math
T(k)=\operatorname{Im}(\overline{q(k)}p(k)).
```

It has degree at most $`2R`$ and vanishes at all the samples. If the winding numbers differ, the continuous relative phase $`\bar u v`$ has nonzero degree, hence takes the value $`-1`$ and provides at least one extra zero away from the samples. A nonzero trigonometric polynomial of degree at most $`2R`$ has at most $`4R`$ distinct zeros, as seen by multiplying by $`e^{2iRk}`$ and applying the polynomial root bound. If $`T`$ vanishes identically, the nonzero relative phase is real everywhere and by continuity is identically $`+1`$ given its value at any sample. Both cases rule out differing winding.

**Below $`4R`$ samples there is always an alias for the class of all positively gapped parents.** This exact obstruction does not fix a common positive lower bound on $`\Delta/J`$. The two sampled states have the same occupied projector at every sample, so access to the full finite Gaussian state does not resolve them.

First, the uniform ring of size $`4R-1`$ has a compact explicit pair. Put $`z=e^{ik}`$ and

```math
Q(z)=(1+z)(z^{2R-1}-2),\qquad B(z)=1-2z^{2R},
\qquad q_\pm(z)=z^{-R}\bigl(Q(z)\pm\varepsilon B(z)\bigr).
```

For $`|z|=1`$,

```math
\operatorname{Im}(\overline Q B)
=3\bigl(\sin((2R-1)k)+\sin(2Rk)\bigr)
=6\sin((4R-1)k/2)\cos(k/2).
```

Hence $`B/Q`$ is real at the sampled nodes, and $`1\pm\varepsilon B/Q`$ is positive there for sufficiently small $`\varepsilon`$. The only unit-circle zero of $`Q`$ is $`-1`$. At this root $`Q'(-1)=-3`$ and the perturbing polynomial has value $`B(-1)=-1`$. The displaced zeros therefore have real positions $`-1\mp\varepsilon/3+O(\varepsilon^2)`$. All other zeros remain outside the unit circle. The winding numbers are $`-R`$ and $`1-R`$ by the argument principle.

For general $`N\le4R-1`$, choose a point $`z_0`$ off the sample set and rotate the coordinate so $`z_0=-1`$. Use $`Q=(1+z)(z-2)^{2R-1}`$, with precisely one simple unit-circle root. The real-linear map taking a complex polynomial $`B`$ of degree at most $`2R`$ to $`\operatorname{Im}(\overline Q B)`$ on the unit circle has image equal to the space of real degree-$`2R`$ trigonometric polynomials that vanish at $`z_0`$. To see surjectivity, use the reciprocal polynomial $`Q^\#(z)=z^{2R}\overline{Q(1/\bar z)}`$. The kernel condition gives $`Q^\# B=B^\# Q`$. The greatest common divisor of $`Q,Q^\#`$ is $`1+z`$, so $`B=(z-2)^{2R-1}(a+bz)`$. Its quotient by $`Q`$ is real on the unit circle exactly when $`a=\bar b`$, which leaves two real dimensions. The domain has real dimension $`4R+2`$, and the target subspace has dimension $`4R`$.

Prescribe an image polynomial as the product of $`4R`$ half-angle sine factors, one for each sample, one for $`z_0`$, and any remaining factors for additional distinct circle points. It is a periodic real trigonometric polynomial of degree at most $`2R`$ and has a simple zero at $`z_0`$. With $`B`$ any preimage, $`Q\pm\varepsilon B`$ again have identical sampled phases for small positive $`\varepsilon`$. Their circle root moves to opposite sides of the unit circle. Indeed the radial derivative of the root of $`Q+tB`$ at $`t=0`$ is $`-\operatorname{Re}[B(z_0)/(z_0Q'(z_0))]`$, equal to the nonzero angular derivative of $`\operatorname{Im}(\overline Q B)`$ at $`z_0`$ divided by $`|Q'(z_0)|^2`$. The rest of the roots stay off the circle. This gives winding numbers differing by one. The pole factor $`z^{-R}`$ puts both perturbed symbols into the original range promise.

## A robust separation on the uniform ring

Suppose both parents satisfy the common gap and norm-sum promises in the model and $`N\ge4R`$ is a uniform grid. If the maximum discrepancy between their sampled phase moments is $`\eta`$, their winding numbers must agree when

```math
\eta<\eta_*=\frac{(\Delta/J)^4}{2(4R+1)} .
```

For a candidate and the true phase, the discrete energy inequality shows

```math
\frac1N\sum_j |q(k_j)|\,|u(k_j)-v(k_j)|^2\le2J\eta.
```

Since $`|q|,|p|\le J`$ and $`|\operatorname{Im}(\bar u v)|\le|u-v|`$, this gives $`N^{-1}\sum_j T(k_j)^2\le2J^4\eta`$. When $`N\ge4R+1`$, uniform sampling integrates the squared norm of a degree-$`2R`$ trigonometric polynomial exactly. Cauchy–Schwarz over the $`4R+1`$ Fourier coefficients gives $`\|T\|_\infty^2\le(4R+1)2J^4\eta`$. Different winding would force $`\bar u v`$ to attain $`i`$, at which point $`|T|\ge\Delta^2`$. This contradicts $`\eta<\eta_*`$.

At the endpoint $`N=4R`$, shift the momentum origin so the points are $`2\pi j/N`$. Decompose $`T=S+a\sin(2Rk)`$ with no sine at the Nyquist frequency in $`S`$. The sample squares bound the continuum mean of $`S^2`$. All the lower harmonics have their usual norms, and the sampled cosine at Nyquist has mean square $`1`$ instead of $`1/2`$. Thus the bound on $`\|S\|_\infty^2`$ is the same as the preceding bound on $`\|T\|_\infty^2`$. In addition every sample satisfies

```math
|u(k_j)-v(k_j)|^2\le \frac{2NJ\eta}{\Delta}<1.
```

The principal relative phase at every node lies strictly between $`-\pi/3`$ and $`\pi/3`$. If the total winding difference is nonzero, a continuous relative phase lift on at least one grid interval, including the periodic wrap interval, must connect these near-zero phases with a nonzero integer offset of $`2\pi`$. It therefore passes both $`i`$ and $`-i`$ in that interval. Accordingly $`T`$ takes values at least $`\Delta^2`$ and at most $`-\Delta^2`$ there. The invisible sine has fixed sign inside the interval. Whichever sign its contribution has, at one of these points the visible part $`S`$ must have modulus at least $`\Delta^2`$. This again violates its uniform bound.

Finite noisy data can therefore certify winding information-theoretically at the sharp system size. Given phase moment errors below $`\eta_*/3`$, the true parent belongs to the gap- and strength-constrained confidence set of models within $`\eta_*/3`$ of the observed moments. All members have the same winding by the separation bound. This argument does not supply a polynomial-time search in that finite-ring confidence set. The separate continuum decoder is convex. The finite-size threshold refers to scalar chiral symbols, not arbitrary multiband chiral Hamiltonians.

## Connections

Hannukainen and Cooper give local diagnostics for inversion-symmetric SSH-type models and discuss a chiral marker using flattened covariance. Jones and Verresen analyze correlations and topological string order in Laurent-polynomial free-fermion chains. Here the inverse problem is to identify winding uniformly over the unknown range-$`R`$ scalar parent from short equilibrium correlations, including exact ambiguities in finite ring states.

- [Hannukainen and Cooper, Characterizing topology at nonzero temperature](https://arxiv.org/abs/2512.00464)
- [Jones and Verresen, Exact correlations in topological quantum chains](https://arxiv.org/abs/2105.13359)
