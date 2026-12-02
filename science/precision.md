# Measurement precision near a Chern transition

The [moment theorem](theory.md) has two independent resource statements. The spatial diameter of each measurement is at most the hopping range. The precision required of those measurements depends on the gap. A family of two-band insulators shows that this dependence is intrinsic even when the range is fixed at one cell.

## Obtaining the moments

For two distinct fermionic modes $`i,j`$, equal-time covariance is obtained from the occupation difference after one of two calibrated two-mode rotations. Rotate into the symmetric and antisymmetric modes to measure the real quadrature. Add a relative phase of $`\pi/2`$ before that rotation to measure the imaginary quadrature. The two scores are the eigenvalues of $`c_i^\dagger c_j+c_j^\dagger c_i`$ and $`i(c_j^\dagger c_i-c_i^\dagger c_j)`$, respectively. Both scores lie between minus one and one. Self-correlations are occupations. The protocol requires access to a phase-calibrated two-mode measurement at the selected separation. The depth of synthesizing that measurement from a particular gate layout is a separate resource.

Use one selected pair on each fresh independent ground-state preparation, with every preparation counted. In two dimensions, for $`m`$ orbitals per cell and hopping radius $`R`$, there are $`O(m^2 R^2)`$ real scores to estimate. Entrywise precision $`\eta/m`$ suffices for operator-norm precision $`\eta`$ on each covariance block. Hoeffding's inequality and a union bound give the sufficient preparation count

```math
O\!\left(m^4 R^2 \eta^{-2}\log\frac{mR}{\alpha}\right)
```

at confidence at least $`1-\alpha`$. At fixed $`m`$ the sufficient moment tolerance $`\eta`$ from the theorem yields an upper count of order $`R^6(J/\Delta)^6\log(R/\alpha)`$. This bound uses one pair on each preparation.

## A lower bound for any single-region measurement

Fix $`R=1`$, two orbitals per cell, and the two-band symbols

```math
H_\pm(k)=\sin k_x\,\sigma_x+\sin k_y\,\sigma_y+
(2\pm\delta+\cos k_x+\cos k_y)\,\sigma_z,
\qquad 0\lt \delta\leq 1/4.
```

The coefficient norm sum is at most seven. The half-gap is exactly $`\delta`$. Indeed, for $`m_0=2\pm\delta`$, the squared positive energy is separately increasing in each cosine since $`m_0\gt 1`$. Its minimum occurs at $`k=(\pi,\pi)`$. The two ground states have different Chern numbers. Their minimum required number of independent preparations at error at most $`\alpha\leq 1/4`$ obeys

```math
n\geq c\,\delta^{-2}\log(1/\alpha).
```

This bound holds for arbitrary measurements supported on one region of diameter at most one per preparation, with region and measurement chosen adaptively from earlier classical outcomes. It includes measurements of the complete four-cell block with both orbitals in each cell.

**Covariance difference.** Let $`H_0`$ be the critical symbol and $`d_0(k)`$ its Pauli-vector coefficient. Its norm has a linear zero at $`k_0=(\pi,\pi)`$ and is strictly positive away from that point. In a fixed coordinate neighborhood of the zero, the change in the unit Pauli vectors between the two alternatives is bounded by a constant times

```math
\min\!\left\{1,\frac{\delta}{\lVert k-k_0\rVert}\right\}.
```

Use boundedness when $`\lVert k-k_0\rVert`$ is at most a constant times $`\delta`$. On the rest of the neighborhood, normalize the vectors and use $`\lVert d_0(k)\rVert\geq c_0\lVert k-k_0\rVert`$. Outside that neighborhood the change is $`O(\delta)`$ by the positive minimum of $`\lVert d_0\rVert`$. The two-dimensional integral of the displayed bound is $`O(\delta)`$. Each entry of the difference of the two block covariances is therefore $`O(\delta)`$. On this fixed block, the finite Wick formulas express the matrix elements of the Gaussian density operators as fixed polynomials in the covariance. Their Hilbert–Schmidt distance is $`O(\delta)`$.

**A full-rank limiting marginal.** A restricted covariance eigenvalue of zero or one at the critical point would give a nonzero finite-support one-particle vector wholly in one band. In momentum space its components are Laurent polynomials. Since $`H_0 v=\pm E v`$ almost everywhere, a nonzero component expresses $`E`$ as a rational function of $`z=e^{ik_x},w=e^{ik_y}`$. Its square would agree as a rational function with

```math
E^2=6+4(\cos k_x+\cos k_y)+2\cos k_x\cos k_y.
```

Equality on the torus implies the Laurent-polynomial identity after clearing denominators, by uniqueness of finite Fourier coefficients. Over the field $`\mathbb C(w)`$, the displayed expression has a simple pole at $`z=0`$. The pole order of a rational square must be even. Thus every restricted covariance eigenvalue lies strictly between zero and one. Diagonalizing this restricted covariance gives a product spectrum for the gauge-invariant Gaussian density operator, so the limiting block state is full rank.

**Single-copy information.** By continuity the two full block density operators are bounded below by a fixed positive multiple of the identity for sufficiently small $`\delta`$. Along their line segment, the Hessian of $`\mathrm{tr}(\rho\log\rho)`$ in direction $`A`$ is bounded above by a constant times $`\lVert A\rVert_2^2`$. This follows from the integral derivative of the logarithm and the common lower bound on the eigenvalues. Integrating the Hessian gives block quantum relative entropy $`O(\delta^2)`$.

By translation invariance, every allowed region is a restriction of the same full block. Data processing bounds the relative entropy of any conditional single-shot outcome by $`O(\delta^2)`$. The classical chain rule then bounds the whole adaptive transcript by $`O(n\delta^2)`$. Distinguishing the two classes with error at most $`\alpha`$ implies transcript relative entropy at least $`d_{\mathrm{bin}}(1-\alpha\,\|\,\alpha)`$, which is of order $`\log(1/\alpha)`$ in the stated confidence regime.

The preparation exponent at fixed range and band count lies between the lower exponent two and the sufficient exponent six of the convex reconstruction. Simultaneously reading widely separated regions and correlating their outcomes defines a different spatial access model.
