# Scalar winding on a line and a finite ring

Fix the sublattice labels, unit-cell convention and momentum orientation. A scalar chiral Hamiltonian with occupied negative-energy band has the form

```math
H(k)=
\begin{pmatrix}
0 & q(k)\\ \overline{q(k)} & 0
\end{pmatrix},\qquad
q(k)=\sum_{r=-R}^R q_r e^{irk},\qquad
\sum_r |q_r|\le J,\qquad |q(k)|\ge\Delta\gt 0 .
```

Write $`u=q/|q|`$. The off-diagonal entry of the occupied projector is $`P_{AB}=-u/2`$. Consequently phase moments through order $`R`$ are the corresponding measured covariance entries with a factor $`-2`$. We use accuracy of phase moments in all bounds below. The signed invariant is the degree of $`u`$ in this convention.

## Infinite line

Let $`\mu(dk)=dk/(2\pi)`$ and $`u_r=\int e^{-irk}u(k)d\mu(k)`$. The function $`u`$ is Lipschitz with constant $`K=RJ/\Delta`$, since differentiating normalization removes the radial component of $`q'`$ and divides its remaining component by $`|q|`$. Let $`v`$ be any contraction-valued circle function with $`|v(k)|\le1`$. The scalar energy bound is

```math
\frac{\Delta}{2}\int |u-v|^2\,d\mu
\ \le\ \int |q|(1-\mathrm{Re}(\bar u v))\,d\mu
\ =\ \mathrm{Re}\sum_{r=-R}^R\bar q_r(u_r-v_r)
\ \le\ J\max_{|r|\le R}|u_r-v_r|.
```

The first step uses $`1-\mathrm{Re}(\bar u v)=(|u-v|^2+1-|v|^2)/2`$.

Suppose the data $`\widehat u_r`$ have errors at most $`\eta`$. Choose a periodic mesh with spacing $`h\le\eta/K`$. Fit vertices in the complex unit disk by constraining their adjacent differences to have modulus at most $`Kh`$. Require the exact Fourier moments of the periodic piecewise-linear interpolation $`v`$ to satisfy $`|v_r-\widehat u_r|\le2\eta`$. Each condition is a second-order cone constraint. The interpolation of the true $`u`$ meets the constraints, since its interpolation error is at most $`Kh`$, and the interpolant of any feasible solution remains in the disk with Lipschitz constant $`K`$.

If the uniform discrepancy reached $`1`$, then $`|u-v|\ge1/2`$ on the arc of radius $`1/(4K)`$ about a point of discrepancy. The energy inequality would require $`3J\eta\ge\Delta/(32\pi K)`$. Therefore

```math
\eta\lt \frac{\Delta}{96\pi JK}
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
T(k)=\mathrm{Im}(\overline{q(k)}p(k)).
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
\mathrm{Im}(\overline Q B)
=3\bigl(\sin((2R-1)k)+\sin(2Rk)\bigr)
=6\sin((4R-1)k/2)\cos(k/2).
```

Hence $`B/Q`$ is real at the sampled nodes, and $`1\pm\varepsilon B/Q`$ is positive there for sufficiently small $`\varepsilon`$. The only unit-circle zero of $`Q`$ is $`-1`$. At this root $`Q'(-1)=-3`$ and the perturbing polynomial has value $`B(-1)=-1`$. The displaced zeros therefore have real positions $`-1\mp\varepsilon/3+O(\varepsilon^2)`$. All other zeros remain outside the unit circle. The winding numbers are $`-R`$ and $`1-R`$ by the argument principle.

For general $`N\le4R-1`$, choose a point $`z_0`$ off the sample set and rotate the coordinate so $`z_0=-1`$. Use $`Q=(1+z)(z-2)^{2R-1}`$, with precisely one simple unit-circle root. The real-linear map taking a complex polynomial $`B`$ of degree at most $`2R`$ to $`\mathrm{Im}(\overline Q B)`$ on the unit circle has image equal to the space of real degree-$`2R`$ trigonometric polynomials that vanish at $`z_0`$. To see surjectivity, use the reciprocal polynomial $`Q^\#(z)=z^{2R}\overline{Q(1/\bar z)}`$. The kernel condition gives $`Q^\# B=B^\# Q`$. The greatest common divisor of $`Q,Q^\#`$ is $`1+z`$, so $`B=(z-2)^{2R-1}(a+bz)`$. Its quotient by $`Q`$ is real on the unit circle exactly when $`a=\bar b`$, which leaves two real dimensions. The domain has real dimension $`4R+2`$, and the target subspace has dimension $`4R`$.

Prescribe an image polynomial as the product of $`4R`$ half-angle sine factors, one for each sample, one for $`z_0`$, and any remaining factors for additional distinct circle points. It is a periodic real trigonometric polynomial of degree at most $`2R`$ and has a simple zero at $`z_0`$. With $`B`$ any preimage, $`Q\pm\varepsilon B`$ again have identical sampled phases for small positive $`\varepsilon`$. Their circle root moves to opposite sides of the unit circle. Indeed the radial derivative of the root of $`Q+tB`$ at $`t=0`$ is $`-\mathrm{Re}[B(z_0)/(z_0Q'(z_0))]`$, equal to the nonzero angular derivative of $`\mathrm{Im}(\overline Q B)`$ at $`z_0`$ divided by $`|Q'(z_0)|^2`$. The rest of the roots stay off the circle. This gives winding numbers differing by one. The pole factor $`z^{-R}`$ puts both perturbed symbols into the original range promise.

## A robust separation on the uniform ring

Use the common gap and hopping-strength promises in the model and put
$`g=\Delta/J`$. Here the physical momenta are $`k_j=2\pi j/N`$. A shift of
the momentum origin only rephases the Fourier coefficients. Let $`\eta`$
be the maximum discrepancy between the two parents' sampled phase
moments through $`R`$. For $`2R\lt N\le4R`$, define

```math
m = g^2-\frac{\pi(4R-N)}{2N}.
```

**Uniform-ring certificate.** If $`m\gt0`$ and $`\eta\lt m^2/(2N)`$, then
the two windings agree. In particular, exact data suffice at any
$`2R\lt N\le 4R`$ with

```math
N \gt \frac{4R}{1+2g^2/\pi}.
```

For example, $`g=1/2`$ suffices when $`N=7R/2`$ is an integer. The
certificate then allows a positive moment error on a ring one eighth
smaller than the gap-unconditioned sufficient size $`4R`$.

The discrete energy inequality gives

```math
\frac1N\sum_j |q(k_j)|\,|u(k_j)-v(k_j)|^2\le2J\eta .
```

Therefore each $`|u(k_j)-v(k_j)|^2\le 2N\eta/g`$ and
$`N^{-1}\sum_j |T(k_j)|^2\le2J^4\eta`$ for the imaginary cross-product
$`T=\mathrm{Im}(\bar q p)`$. Also the sum of the absolute Fourier
coefficients of $`T`$ is at most $`J^2`$ by convolution. For $`N\ge4R+1`$,
the uniform grid integrates $`T^2`$ exactly. Cauchy–Schwarz over the
$`4R+1`$ coefficients bounds $`\|T\|_\infty\le J^2\sqrt{2(4R+1)\eta}`$.
Different winding would force the relative phase to attain $`i`$, giving
$`|T|\ge\Delta^2`$. Thus above $`4R`$ the sufficient bound is
$`\eta\lt g^4/[2(4R+1)]`$.

### Fourier coefficients that the ring cannot distinguish

For $`2R\lt N\le4R`$, group the frequencies $`-2R,\ldots,2R`$ by their
residue modulo $`N`$. Each class contains one frequency or a pair spaced
by $`N`$. Split $`T=V+K`$ by putting the coefficient of a singleton into
$`V`$, or the average of the two coefficients into each frequency of a
pair. The remainder $`K`$ vanishes on the grid. Both polynomials are real
because the split preserves conjugate symmetry. Write $`a_\ell`$ for the
sum of the original coefficients in residue $`\ell`$. Parseval on the
sampled grid and the triangle inequality off it yield

```math
\|V\|_\infty\le\sum_{\ell=0}^{N-1}|a_\ell|
\le\sqrt{N\left(\frac1N\sum_j |T(k_j)|^2\right)}
\le J^2\sqrt{2N\eta}.
```

The two coefficients of $`K`$ in each pair are opposites, and their sum
of absolute values is at most that of the original pair. Factoring
their difference of harmonics gives

```math
K(k)=\sin(Nk/2)\,S(k),
\qquad
S(k)=2i\sum_{r=-2R}^{2R-N} K_{r+N}\,e^{i(r+N/2)k}.
```

The function $`S`$ is real and has angular frequencies with absolute
value at most $`(4R-N)/2`$. When $`N`$ is odd these are half-integers.
Its sum of absolute coefficients is that of $`K`$ and is at most
$`J^2`$. It follows directly that

```math
\|S'\|_\infty\le J^2(4R-N)/2.
```

### A winding change forces a sign reversal between samples

The assumed precision gives $`2N\eta/g\lt1`$ since $`m^2\le g^4\le g`$.
The principal argument of the relative phase $`\bar u v`$ at every node
is therefore strictly between $`-\pi/3`$ and $`\pi/3`$. If the winding
numbers differ, some grid interval, including the possible wrap
interval, joins these near-zero angles by a continuous lift with a
nonzero $`2\pi`$ increment relative to the two principal arguments.
The relative phase passes both $`i`$ and $`-i`$ inside that interval,
so $`T`$ takes values at least $`\Delta^2`$ and at most $`-\Delta^2`$.

Put $`D=\Delta^2-\|V\|_\infty`$. The precision condition implies
$`D\gt0`$. At these same two points the invisible part $`K`$ is at
least $`D`$ and at most $`-D`$. Since $`\sin(Nk/2)`$ keeps one sign and
has magnitude at most one on the interval, the values of $`S`$ must
differ by at least $`2D`$. The derivative bound gives an upper bound
of $`J^2(4R-N)\pi/N`$ on this difference. Thus different windings
would require

```math
g^2\le\sqrt{2N\eta}+\frac{\pi(4R-N)}{2N},
```

which violates the certificate condition. At $`N=4R`$ the invisible
part is just a Nyquist sine and the reduced envelope is constant.

### Certification from noisy moments

Use any $`\eta_{\rm sep}\gt0`$ at most the sufficient threshold in the
appropriate size regime. If the componentwise complex error on the
measured moments is strictly below $`\eta_{\rm sep}/2`$, all parents
within that error budget have the same winding. The true parent
belongs to that confidence set. Each moment is measured by the two
bounded quadratures used on the infinite line. Separate preparations
for each quadrature give
$`O(R\,\eta_{\rm sep}^{-2}\log(R/\alpha))`$ sufficient shots at confidence
$`1-\alpha`$. This argument certifies identifiability. Efficient
search of the finite-ring confidence set remains open. The separate
continuum decoder uses a convex fit. The size guarantee concerns
scalar chiral symbols on a uniform ring.

## Identical ring states at a fixed gap

**A gap-to-strength ratio of $`1/7`$ permits an alias at $`N=3R`$.**
Put $`w=e^{iRk}`$ and take

```math
p(k)=-2-3w^{-1}, \qquad q(k)=-1+3(w-w^{-1}).
```

Both have hopping range $`R`$, coefficient norm sum at most $`7`$,
and modulus at least $`1`$ on the continuum circle. The $`p`$ loop
has winding $`-R`$ and the $`q`$ loop has constant real part
$`-1`$ and winding zero. On the $`3R`$ ring, $`w`$ is a cubic root of
unity. There $`q=p/5`$ at $`w=1`$ and $`q=2p`$ at the other two roots.
The occupied projectors and full finite Gaussian states agree.

**Aliases near $`4R`$ with a prescribed gap scale.** For any integer
$`r\ge1`$, use the [uniform alias above](#exact-identification-from-finite-samples)
with base range $`r`$, $`n=4r-1`$, and $`\varepsilon=1/(400r)`$.
The formula for $`\operatorname{Im}(\bar Q B)`$ makes $`B/Q`$ real
on the grid. There $`|Q|\ge|1+z|\ge 2/n`$ and $`|B|\le3`$, so both
$`1\pm\varepsilon B/Q`$ are positive.

On the continuum circle write $`\xi=1+z`$. If $`|\xi|\ge4\varepsilon`$,
then $`|Q\pm\varepsilon B|\ge|\xi|-3\varepsilon\ge\varepsilon`$.
If $`|\xi|\lt4\varepsilon`$, use $`\mathrm{Re}\,\xi=|\xi|^2/2`$,
$`|z^{2r-1}+1|\le(2r-1)|\xi|`$, and $`|B+1|\le4r|\xi|`$. The real
part of $`Q\pm\varepsilon B`$ differs from $`\mp\varepsilon`$ by at
most

```math
(2r+\tfrac12)|\xi|^2+4r\varepsilon|\xi|
\le(48r+8)\varepsilon^2\lt\varepsilon/2.
```

Thus the modulus is at least $`\varepsilon/2`$, and the coefficient
norm sum is at most $`6+3\varepsilon\lt7`$. The same gap argument
holds for every smaller positive perturbation. It preserves the
windings $`-r`$ and $`1-r`$ obtained from the local root splitting.

Now replace $`z`$ by $`z^d`$ for any integer $`d\ge1`$. This keeps
the modulus bound and coefficient norm sum, multiplies the windings
by $`d`$ and repeats the base sample grid. We get an exact alias at

```math
R=rd,\qquad N=(4r-1)d,\qquad
\Delta/J\ge \frac{1}{5600r}.
```

For this family the ratio $`N/R=4-1/r`$ approaches four as the promised
gap ratio goes to zero. At each fixed $`r`$ the gap promise is uniform
as the ring grows. The sufficient quadratic gap-dependent reduction in
ring size and the linear scale of these examples leave the sharp
dependence on the gap ratio open.

## Connections

Hannukainen and Cooper give local diagnostics for inversion-symmetric SSH-type models and discuss a chiral marker using flattened covariance. Jones and Verresen analyze correlations and topological string order in Laurent-polynomial free-fermion chains. Here the inverse problem is to identify winding uniformly over the unknown range-$`R`$ scalar parent from short equilibrium correlations, including exact ambiguities in finite ring states.

- [Hannukainen and Cooper, Characterizing topology at nonzero temperature](https://arxiv.org/abs/2512.00464)
- [Jones and Verresen, Exact correlations in topological quantum chains](https://arxiv.org/abs/2105.13359)
