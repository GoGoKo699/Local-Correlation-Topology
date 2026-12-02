# Topology from ground-state correlations at the hopping range

A gapped, translation-invariant free-fermion ground state can reveal its band topology using correlations no farther apart than the parent Hamiltonian hops. The decoder only needs an upper bound on that hopping range and on the total hopping strength, together with a lower bound on the spectral gap. Its measurement radius is independent of the correlation length. Its required accuracy depends on the gap.

## Model and result

Use a fixed unit-cell basis and physical orientation. For two dimensions let

```math
H(k)=\sum_{\|r\|_\infty\le R}H_r e^{i r\cdot k},\qquad
H_{-r}=H_r^\dagger,\qquad
\sum_r\|H_r\|_{\rm op}\le J,\qquad
\sigma(H(k))\cap(-\Delta,\Delta)=\varnothing,
```

where $`k\in\mathbb T^2`$, $`R\ge 1`$ is an integer, and $`0<\Delta\le J`$. The $`m`$ orbitals per unit cell and the Fermi level at zero are part of the model. Occupy the negative-energy bands to obtain a number-conserving Gaussian ground state with occupied projector $`P(k)=\mathbf 1_{H(k)<0}`$. Fix the correlation convention so the accessible coefficients are

```math
P_r=\int_{\mathbb T^2}e^{-i r\cdot k}P(k)\,d\mu(k),\qquad
d\mu(k)=\frac{d^2k}{(2\pi)^2}.
```

These are the two-point matrices at displacement $`r`$ in that convention, with phase-sensitive hopping quadratures available. Each shot uses one chosen region on a fresh preparation. For the sharp-radius comparison the region has maximum cell distance in $`\ell^\infty`$ at most the stated measurement radius. Gathering outcomes from disjoint distant regions of the same copy would constitute a measurement on their union.

Write $`B=\sum_r\|H_r\|_*`$, where $`\|\cdot\|_*`$ is the nuclear norm. The protocol can use the public bound $`B_0=mJ`$, or any supplied upper bound on $`B`$. If every $`\widehat P_r`$ with $`\|r\|_\infty\le R`$ has operator-norm error at most $`\eta`$, a convex feasibility problem recovers the Chern number whenever

```math
0<\eta<\frac{\Delta}{196608\pi^2 B_0 K^2},\qquad
K=\frac{RJ}{2\Delta}.
```

In particular the sufficient accuracy scales as $`(\Delta/J)^3/R^2`$ with fixed $`m`$. Even exact knowledge of every one-region Gaussian marginal of diameter smaller than $`R`$ can fail to determine the Chern number. The shorter-radius counterexample below applies at a fixed positive gap-to-budget ratio.

## Energy witness

If $`V(k)`$ is any Hermitian contraction with $`0\le V(k)\le I`$, then

```math
\begin{aligned}
\operatorname{tr}[H(V-P)]
&\ge \Delta\,\operatorname{tr}[P(I-V)+(I-P)V]\\
&\ge \Delta\|P-V\|_F^2 .
\end{aligned}
```

For the first inequality restrict to the occupied and empty subspaces of $`H(k)`$. The occupied block gives $`\operatorname{tr}[(-H)P(I-V)P]`$ and the empty block gives $`\operatorname{tr}[H(I-P)V(I-P)]`$. They are both nonnegative and each absolute band energy is at least $`\Delta`$. The second inequality follows since its trace difference is $`\operatorname{tr}(V-V^2)\ge0`$. Integrating pairs the finitely supported coefficients of $`H`$ with the same Fourier coefficients of $`V-P`$, so

```math
\Delta\int\|P-V\|_F^2\,d\mu
\le \int\operatorname{tr}[H(V-P)]\,d\mu
\le B_0\max_{\|r\|_\infty\le R}\|V_r-P_r\|_{\rm op}.
```

This bound uses the unknown Hamiltonian in the proof. The program only uses $`R,J,\Delta,m`$ and the measured moments.

## Convex decoder

The occupied projector obeys $`\|\partial_j P\|_{\rm op}\le K`$ in either coordinate. Differentiate $`P^2=P`$ to see that its derivative is off-diagonal in the occupied and empty decomposition. Differentiating $`[H,P]=0`$ gives the Sylvester equation for the occupied-to-empty block. After changing the sign of the occupied Hamiltonian, its positive operators on both sides are bounded below by $`\Delta`$. The integral solution $`X=\int_0^\infty e^{-tA}Ye^{-tD}\,dt`$ therefore has $`\|X\|\le\|Y\|/(2\Delta)`$. The Hermitian off-diagonal matrix has norm $`\|X\|`$, and $`\|\partial_j H\|\le RJ`$.

1. Choose a uniform periodic grid with spacing $`h\le\eta/(4K)`$ in each direction. Introduce one Hermitian vertex matrix $`V_a`$ per grid point and use its continuous periodic bilinear interpolation $`V(k)`$.
2. Require $`0\le V_a\le I`$ and $`\|V_{a+e_j}-V_a\|_{\rm op}\le Kh`$. Require $`\|V_r-\widehat P_r\|_{\rm op}\le2\eta`$ for each measured displacement, where $`V_r`$ is the exact integral of this interpolant against the Fourier basis. The integrals are fixed linear combinations of the vertices. The norm constraints are semidefinite constraints, using a block positive semidefinite matrix for a complex Fourier residual.
3. Return the first Chern number of $`W(k)=\mathbf 1_{V(k)>1/2}`$.

Feasibility follows by interpolating the true vertex values of $`P`$. They meet the slope and contraction conditions, and the interpolant differs uniformly from $`P`$ by at most $`2Kh\le\eta/2`$. If needed for numerical solution, mix this feasible interpolant slightly toward $`I/2`$. For example, mixing weight $`\eta/2`$ gives slack in the vertex and slope inequalities and spends at most $`\eta/4`$ more on moment error. A computed solution can be checked directly against the displayed inequalities. The certified solution need only satisfy those inequalities. The transformed variables are Hermitian, not necessarily real, and the Fourier coefficients need not be Hermitian individually.

For any feasible solution $`\max_r\|V_r-P_r\|\le3\eta`$, and each coordinate derivative of the interpolant is bounded by $`K`$ inside the cells. If $`\|V(k_0)-P(k_0)\|\ge1/4`$ somewhere, then $`\|V-P\|\ge1/8`$ on the square of radius $`1/(32K)`$ about $`k_0`$. Hence the energy inequality requires $`3\eta B_0\ge\Delta/(65536\pi^2K^2)`$, contradicting the stated precision. Thus $`\|V-P\|_\infty<1/4`$, each eigenvalue of $`V`$ lies in $`[0,1/4]\cup[3/4,1]`$, and spectral thresholding of $`(1-s)P+sV`$ at $`1/2`$ gives a continuous projector homotopy. This certifies the Chern number of $`W`$.

The finite SDP has a number of grid vertices polynomial in $`K/\eta`$. The promise and tolerance give an explicit precision dependence. A solver or readout device that cannot verify the declared constraints or measurement error has not certified the index.

### Extracting the integer with a rounding certificate

A contour centered at $`1`$ with radius $`1/2`$ encloses the occupied cluster of $`V(k)`$ and stays at least $`1/4`$ from its spectrum. Within each original grid cell, resolvent differentiation under the contour gives

```math
\|\partial_j W\|\le 8K,\qquad
\|\partial_j\partial_\ell W\|\le 8\,\|\partial_j\partial_\ell V\|+64K^2.
```

For bilinear interpolation a pure second derivative is zero and a mixed derivative is bounded by $`2K/h`$. With $`A=8K`$ and $`D=16K/h+64K^2`$, each coordinate derivative of the curvature density $`f=\operatorname{tr}(W[\partial_1 W,\partial_2 W])/i`$ is bounded in each closed cell by $`m(2A^3+4AD)`$ using its one-sided smooth extension. Therefore, integrate by refining each original cell separately. For a subdivision into cells of side at most $`\ell`$, the midpoint-rule error in the normalized curvature integral is at most $`2\pi m(2A^3+4AD)\ell`$. Numerical error in the evaluated curvature can be included in the same error budget. Round to the unique integer when the total error is below $`1/2`$.

The curvature formula $`\int f\,d^2k/(2\pi)`$ applies to the continuous projector that is smooth on each cell. One justification is periodic mollification of $`V`$ followed by its fixed spectral threshold. The smooth projectors are homotopic to $`W`$ for small mollification scale. Their derivatives agree in the limit away from cell boundaries and stay uniformly bounded by the contour estimates. Dominated convergence gives the piecewise curvature integral. This provides a direct computational route without choosing gauges for eigenvectors.

## Shorter regions can be exactly blind

For $`R\ge 1`$ take the two-band Hamiltonians

```math
H_\pm(k)=\bigl(\,\pm\sin(R k_x),\ \sin(R k_y),\
-1+\cos(R k_x)+\cos(R k_y)\,\bigr)\cdot\boldsymbol{\sigma}.
```

The squared band energy is $`1+2(1-\cos(Rk_x))(1-\cos(Rk_y))\ge1`$. The coefficient norm sum is at most $`5`$, since the four nonzero-displacement coefficients each have norm $`1`$ and so does the onsite coefficient. The degree-one two-band model at $`R=1`$ has a single preimage of the north pole with positive Jacobian for the plus map. Composing with $`(k_x,k_y)\mapsto(Rk_x,Rk_y)`$ multiplies the degree by $`R^2`$, while reflection reverses its sign. The occupied bands therefore have opposite Chern numbers of magnitude $`R^2`$ in the same orientation.

Every Fourier coefficient of the two occupied projectors is at a displacement in $`R\mathbb Z^2`$. The zero-displacement matrices are equal by change of variable under reflection. Therefore any region of diameter strictly smaller than $`R`$ has exactly the same restricted covariance matrix for both models. A number-conserving Gaussian reduced state is fixed by this covariance matrix, since its occupation moments obey Wick's rule. This proves that no measurement on one such region per copy can distinguish them, including an adaptive choice of regions across fresh copies.

## Finite preparations and finite periodic devices

The [measurement account](precision.md) derives the copy upper bound from separate bounded two-mode quadratures. It also gives a gap-dependent converse for arbitrary measurements in a single allowed region.

A periodic $`N\times N`$ device with the same Bloch Hamiltonian and occupied bands supplies grid-averaged moments instead of the continuum integrals. The per-moment bias can be put into the supplied error budget. An elementary bound is $`2\pi(K+R)/N`$, obtained by integrating the Lipschitz difference of $`e^{-ir\cdot k}P(k)`$ over cells centered at each physical momentum. There is also an exponential estimate. Set

```math
\sigma=\frac{1}{2R}\log\!\left(1+\frac{\Delta}{4J}\right),\qquad
Q=\frac{4(J+3\Delta)}{3\pi\Delta}.
```

For $`|\operatorname{Im}k_j|\le\sigma`$, the complex Hamiltonian differs from the real Hamiltonian at $`\operatorname{Re}k`$ by at most $`J(e^{2R\sigma}-1)=\Delta/4`$. The rectangle with real sides $`-J-\Delta`$ and $`0`$ and imaginary sides $`\pm\Delta`$ encloses the negative spectrum at real $`k`$. Its resolvent stays bounded by $`4/(3\Delta)`$ throughout that strip by the Neumann series. The occupied Riesz projector therefore continues analytically with norm bounded by $`Q`$. Moving the Fourier contour gives $`\|P_s\|\le Q e^{-\sigma\|s\|_1}`$. Aliasing on the physical momentum grid then bounds the bias by

```math
Qe^{2\sigma R}
\left[\left(\frac{1+e^{-\sigma N}}{1-e^{-\sigma N}}\right)^2-1\right].
```

This applies to a square periodic device and also bounds a rectangular one with $`N`$ set to the smaller linear size. Combining sampling error, known systematic error and finite-size bias within the declared moment tolerance gives a valid continuum certificate. The separate [one-dimensional finite-ring theorem](finite-ring.md) gives an exact, gap-independent size threshold for scalar winding and a different stability estimate at that threshold.


## Prior methods and scope

Ringel and Kraus extract band topology from a local ground-state correlation matrix in a patch sized using the correlation length. Their real-space setting can handle disorder. Bianco and Resta's local Chern marker gives a real-space expression in terms of the occupied projector. The finite-range limitation here enters through the energy witness and gives a matching minimum observation radius for the translation-invariant problem with one-region access. The proofs and measurement counts here assume the band-ground-state promise. They leave optimal gap-dependent copy complexity and robustness to model violations open.

- [Ringel and Kraus, Determining topological order from a local ground-state correlation function](https://doi.org/10.1103/PhysRevB.83.245115)
- [Bianco and Resta, Mapping topological order in coordinate space](https://doi.org/10.1103/PhysRevB.84.241106)
- [Qi, Wu and Zhang, Topological quantization of the spin Hall effect in two-dimensional paramagnetic semiconductors](https://doi.org/10.1103/PhysRevB.74.085308)
