# From Bloch bands to topology from short correlations

A cold-atom or solid-state device can supply repeated preparations of a filled
band with unknown hopping amplitudes. Suppose two-mode
readout reaches only as far as the longest hopping. Can its equal-time data
still determine a winding or Chern number? This project answers that question
for gapped translation-invariant free fermions and gives examples that require
the full hopping range.

## Read the single anchor

Use **János K. Asbóth, László Oroszlány, and András Pályi, _A Short Course on
Topological Insulators_**, arXiv:1509.02295v1. The references below use the
printed page numbers of the September 2015 preprint. Basic quantum mechanics,
matrix diagonalization and Fourier series are enough to start. Visit the
[arXiv record](https://arxiv.org/abs/1509.02295v1) or the
[Academy repository PDF](https://real.mtak.hu/64851/1/1509.02295.pdf).

| Project use | Read in the preprint | Carry forward |
| --- | --- | --- |
| Cells, Bloch matrices and gaps | Section 1.2, pp. 3–6, especially Eqs. (1.14)–(1.18) | Fourier transformation converts a hopping displacement into a Bloch harmonic. |
| Chiral symmetry and winding | Sections 1.4.1–1.4.3, pp. 9–14, especially Eqs. (1.37)–(1.40) | An off-diagonal matrix element defines a loop whose winding survives a deformation that avoids zero. |
| Berry curvature and the Chern number | Sections 2.1.4 and 2.2.3–2.2.4, pp. 24–25 and 27–30 | Gauge-independent Berry flux on the torus yields an integer. The discrete formula gives geometric intuition for numerical readout. |
| Occupied subspaces in two-band examples | Sections 2.5.1–2.5.3, pp. 35–39 | The two-band Hamiltonian maps the Brillouin zone to Bloch directions, and individual eigenvectors may require multiple gauges. |
| The two-dimensional witness | Section 6.1, beginning on p. 80, especially Eq. (6.1) and the phase diagram | The Qi–Wu–Zhang model supplies a concrete nonzero Chern band that we reflect and dilate to test spatial readout. |

The book starts with a specified Bloch Hamiltonian. This project's input is
the state it prepares. The bridge below supplies the path from measured
correlations to the occupied subspace. Follow the [30 milestones](MILESTONES.md)
for the complete route and the [theory](../science/theory.md) for the precise
promises, bounds and proofs.

## Translate the notation

| Anchor object | Project notation | Interpretation |
| --- | --- | --- |
| Bulk matrix, written $`\widehat H(k)`$ | $`H(k)=\sum_r H_r e^{ik\cdot r}`$ | The matrix acting on orbitals in one cell's Bloch fiber. Its hopping coefficients are unknown. |
| SSH off-diagonal element $`h(k)`$ | $`q(k)`$ and $`u(k)=q(k)/\lvert q(k)\rvert`$ | The upper-right entry and its unit-modulus phase in a fixed sublattice convention. Align the Fourier sign and orientation before comparing signed windings. |
| A filled band or family of filled eigenvectors | $`P(k)=\mathbf 1_{(-\infty,0)}(H(k))`$ | The gauge-independent projector below the common Fermi level. |
| QWZ staggered onsite parameter $`u`$ | $`m_0`$ in the two-band witness | The scalar mass. The symbol $`u(k)`$ above is reserved for the chiral phase. |
| A gapped dispersion | $`\Delta`$ and $`J`$ | A lower bound on the distance of the spectrum from zero and an upper bound on the sum of hopping coefficient norms. |
| Berry curvature on the Brillouin torus | First Chern number of $`\mathrm{Ran}P(k)`$ | The same integer obtained from the occupied subspaces, including when there is no single continuous choice of eigenvector. |
| Lattice Fourier harmonics | $`P_r=\int e^{-ik\cdot r}P(k)\,d\mu(k)`$ | The equal-time covariance blocks at cell displacement $`r`$. The Brillouin measure $`\mu`$ is normalized. |

## An exact example to work through

Put one occupied mode in each Bloch fiber of the chiral matrix
$`H(k)=\left(\begin{smallmatrix}0&q(k)\\\overline{q(k)}&0\end{smallmatrix}\right)`$.
Squaring gives $`H(k)^2=|q(k)|^2I`$, so the negative-energy projector has
diagonal entries $`1/2`$ and upper-right entry $`-u(k)/2`$. Filling all the
negative-energy modes produces a number-conserving Gaussian state whose
two-point correlations are the Fourier coefficients of this projector.

Take the two flat dimers $`q_+(k)=e^{iRk}`$ and $`q_-(k)=e^{-iRk}`$. At every
displacement strictly smaller than $`R`$, both models have the same data.
The onsite covariance is $`I/2`$ and all smaller offsite blocks vanish.
Every Gaussian marginal on a single region of diameter less than $`R`$
therefore agrees. The phases wind $`+R`$ and $`-R`$ times. At
displacement $`R`$ the cross-orbital block distinguishes the two. If the
matrix entry is $`\langle A\rangle`$ for a hopping operator
$`A=c_j^\dagger c_i`$, rotations of the two modes followed by occupation
readout measure $`A+A^\dagger`$ and $`-i(A-A^\dagger)`$ in separate settings.
Their means give twice the real and imaginary parts. Independent
preparations supply repeated samples for each setting.

This example explains the spatial obstruction. Positive results for
general dispersive bands need a way to use short moments even when the
occupied projector has Fourier coefficients at many longer displacements.

## From measured moments to a global invariant

Fit a continuous matrix function $`V(k)`$ satisfying $`0\le V(k)\le I`$ to
the measured short moments. Use a mesh with known Lipschitz bounds derived
from the gap and hopping strength. The fit also constrains its neighboring
mesh values. A large pointwise error must then persist over a neighborhood
of a minimum size in the Brillouin zone.

For the true occupied projector $`P(k)`$, the band gap gives the pointwise
energy penalty

```math
\mathrm{Tr}[H(k)(V(k)-P(k))]
\;\ge\;
\Delta\|V(k)-P(k)\|_\mathrm{F}^2.
```

An error moves some weight out of negative-energy states or into
positive-energy states. Integration pairs the finite Fourier series
of $`H`$ with only the fitting residuals through distance $`R`$. The
coefficients of $`H`$ are unavailable during the measurement and fit.
Their known norm bound suffices to control this pairing in the proof.
Combining the integrated penalty with the Lipschitz bound forces uniform
closeness at sufficiently small input error. Threshold the spectrum of
$`V(k)`$ at $`1/2`$. Interpolating between $`V`$ and $`P`$ leaves that
threshold open, so the resulting occupied subspaces have the same Chern
number. The chiral variant uses a disk-valued fit and interpolates its
complex phase to $`u(k)`$ along a path that avoids zero.

The gap sets the required precision, and the hopping range sets the
spatial reach. A finite ring imposes a further constraint because it
supplies only the phase values at its physical momenta. The
[finite-ring argument](../science/finite-ring.md) identifies when those
values determine the continuum scalar winding. Below four momenta per
unit of hopping range, the uniform grid hides some Fourier modes of the
imaginary cross-product. A winding change would need this hidden part to
reverse sign within one cell. The gap sets the required amplitude, and the
Fourier range limits how fast the hidden envelope can change. Compare this
certificate with the [identical finite states at a fixed gap](../science/finite-ring.md#identical-ring-states-at-a-fixed-gap).
