# Project understanding map

These 30 milestones follow the scientific argument from single-particle bands to a static topology certificate. The 12 background milestones connect the state, measurement and invariants. The 18 narrative milestones develop the energy witness, the sharp spatial limit and the separate finite-ring obstruction.

The [Asbóth–Oroszlány–Pályi bridge](README.md) translates the single educational anchor into the notation and readout assumptions used here. The links below point to the project theory or to the relevant pages of that same preprint.

| Milestones | Connection |
| --- | --- |
| [M01–M06](#m01-cells-and-orbital-labels) | Lattice, ground state, covariance and physical measurements |
| [M07–M12](#m07-gauge-and-occupied-subspaces) | Gauge, invariants and the static inverse problem |
| [M13–M20](#m13-weight-outside-the-occupied-band) | Energy principle, convex fit and topological stability |
| [M21–M24](#m21-flat-dimers-separate-winding-and-local-data) | Exact obstructions and the optimal spatial reach |
| [M25–M28](#m25-the-sampled-projector-on-a-ring) | Finite samples, sharp size threshold and noise |
| [M29–M30](#m29-what-the-examples-check) | Verification and the complete resource picture |

## Background and preliminaries

### M01 Cells and orbital labels

**Central question.** What does a range mean when a cell contains several modes?

**Understanding target.** Use cell displacement and fixed orbital labels to specify a pair of modes. Interpret the two-dimensional range as the maximum of the absolute coordinate displacements.

**Prerequisites.** None.

**Conceptual connection.** A readout of short cell diameter can still use multiple orbitals in each of its cells.

**Sources.** [Anchor §1.1](https://real.mtak.hu/64851/1/1509.02295.pdf#page=9) · [notation](README.md#translate-the-notation).

### M02 Quadratic ground states

**Central question.** What does preparing a band ground state mean for fermions?

**Understanding target.** Explain how a number-conserving quadratic Hamiltonian is built from its one-particle matrix and how the many-body ground state fills its negative-energy one-particle modes.

**Prerequisites.** M01.

**Conceptual connection.** Measuring one input state can reveal its occupied subspace even when the hopping coefficients are unknown.

**Sources.** [From Bloch bands to correlations](README.md#an-exact-example-to-work-through) · [theory](../science/theory.md).

### M03 Bloch matrices and hopping harmonics

**Central question.** How does translation invariance encode a whole lattice in a family of finite matrices?

**Understanding target.** Fourier-transform real-space hopping terms into Bloch harmonics. Recognize how the displacement sign in the Fourier convention controls the orientation of the phase.

**Prerequisites.** M01–M02.

**Conceptual connection.** A finite hopping range gives bounded Fourier degree for the Hamiltonian and a known upper bound on how fast it can vary.

**Sources.** [Anchor §1.2](https://real.mtak.hu/64851/1/1509.02295.pdf#page=11) · [notation](README.md#translate-the-notation).

### M04 Energy gap and spectral flattening

**Central question.** Which parts of a gapped band structure survive flattening?

**Understanding target.** Identify the positive half-gap at the common Fermi level and the occupied projector. Understand why flattening preserves the occupied space as the gaps between occupied and empty bands stay open.

**Prerequisites.** M02–M03.

**Conceptual connection.** Topology depends on the band spaces and their variation even when different energies share the same projector.

**Sources.** [Anchor §1.2.1](https://real.mtak.hu/64851/1/1509.02295.pdf#page=13) · [theory](../science/theory.md).

### M05 Projectors as two point functions

**Central question.** What data encode the occupied projector in position space?

**Understanding target.** Connect a Slater determinant's one-particle density matrix to the negative-energy Bloch projector and its Fourier moments to displaced cell-pair covariance blocks.

**Prerequisites.** M02–M04.

**Conceptual connection.** Short equal-time data supply a few Fourier coefficients of the projector even when it extends over arbitrarily many displacements.

**Sources.** [Notation and exact example](README.md#translate-the-notation) · [theory](../science/theory.md).

### M06 Two mode readout

**Central question.** How does an experimental setting estimate a complex covariance entry?

**Understanding target.** Relate its two real quadratures to the even hopping observables obtained by combining two modes before occupation readout. Explain what one independent preparation contributes.

**Prerequisites.** M01, M05.

**Conceptual connection.** The protocol uses settings that physically reach at most the supplied displacement and has bounded outcomes for concentration.

**Sources.** [Exact dimer example](README.md#an-exact-example-to-work-through) · [theory](../science/theory.md).

### M07 Gauge and occupied subspaces

**Central question.** Why can topology be expressed without choosing eigenvector phases?

**Understanding target.** Check that the occupied projector is unchanged by any basis change within the occupied space, and that local eigenvectors on different momentum patches may need nontrivial transition functions.

**Prerequisites.** M04.

**Conceptual connection.** A single smooth occupied frame can be obstructed even when the projector remains smooth everywhere.

**Sources.** [Anchor §§2.2.1–2.2.3](https://real.mtak.hu/64851/1/1509.02295.pdf#page=34) · [anchor §2.5.1](https://real.mtak.hu/64851/1/1509.02295.pdf#page=43).

### M08 Chiral phase and winding

**Central question.** Which loop carries the one-dimensional invariant?

**Understanding target.** Use chiral symmetry in the two-band model to identify the off-diagonal Laurent symbol. Read the winding of its phase in a fixed basis and explain the role of avoiding the origin.

**Prerequisites.** M03–M04, M07.

**Conceptual connection.** A loop can keep its winding through a deformation that changes both magnitudes and phases as long as it stays nonzero.

**Sources.** [Anchor §1.4.3, Eqs. (1.37)–(1.40)](https://real.mtak.hu/64851/1/1509.02295.pdf#page=20) · [notation](README.md#translate-the-notation).

### M09 Berry flux and Chern number

**Central question.** How does a two-dimensional family of occupied spaces give a global integer?

**Understanding target.** Connect local Berry curvature and total oriented flux on the Brillouin torus to the first Chern number. Relate the two-band case to the degree of a map defined by the normalized Bloch vector.

**Prerequisites.** M04, M07.

**Conceptual connection.** A gapped homotopy preserves the degree. An orientation reversal changes its sign.

**Sources.** [Anchor §§2.1.4, 2.2.3–2.2.4](https://real.mtak.hu/64851/1/1509.02295.pdf#page=32) · [anchor §2.5.3](https://real.mtak.hu/64851/1/1509.02295.pdf#page=47).

### M10 Gaussian marginals

**Central question.** When do two complete regional measurement records have the same distribution?

**Understanding target.** Use Wick's rule for a number-conserving Gaussian state to see why every single-region marginal is specified by the covariance entries within that region.

**Prerequisites.** M02, M05.

**Conceptual connection.** The covariance equality used in the lower bound is stronger than equality for a chosen pair setting.

**Sources.** [Exact dimer example](README.md#an-exact-example-to-work-through) · [theory](../science/theory.md).

### M11 Measurement span and precision

**Central question.** How do distance, copies and accuracy enter separately?

**Understanding target.** Distinguish the largest pair displacement interrogated on a preparation, independent repetitions used to control statistical error, and the operator-norm tolerance of each recovered covariance block.

**Prerequisites.** M05–M06, M10.

**Conceptual connection.** At small gaps, a fixed spatial reach can be paired with higher precision and more copies.

**Sources.** [Moment fitting bridge](README.md#from-measured-moments-to-a-global-invariant) · [theory](../science/theory.md).

### M12 The static inverse problem

**Central question.** What is promised to the experiment and what must be inferred?

**Understanding target.** State the fixed lattice and orientation, the gap, range and norm-sum bounds, the ground-state and single-region access assumptions, and the invariant to return. Explain how the protocol uses a bound on the hopping coefficients in place of their values.

**Prerequisites.** M01–M11.

**Conceptual connection.** These promises identify exactly which data and resources the upper procedure and lower examples share.

**Sources.** [Reading bridge](README.md) · [theory](../science/theory.md).

## Narrative and innovation

### M13 Weight outside the occupied band

**Central question.** Why does a trial contraction have an energy cost?

**Understanding target.** Block the trial matrix into the true occupied and empty subspaces. Identify the penalties for a missing occupied component and a spuriously occupied positive-energy component.

**Prerequisites.** M04, M12.

**Conceptual connection.** The band gap puts an explicit positive coefficient in front of each kind of mistake.

**Sources.** [Moment fitting bridge](README.md#from-measured-moments-to-a-global-invariant) · [theory](../science/theory.md).

### M14 From energy cost to a quadratic error

**Central question.** How does the contraction property strengthen the witness?

**Understanding target.** Show that the penalty divided by the half-gap controls the squared Frobenius error between the trial contraction and the occupied projector, using positivity of $`V-V^2`$.

**Prerequisites.** M13.

**Conceptual connection.** A linear functional of a trial matrix bounds a nonlinear error that can later control topology.

**Sources.** [Theory](../science/theory.md).

### M15 The energy depends on short moments

**Central question.** Why may the true Hamiltonian appear in a proof without being supplied to the decoder?

**Understanding target.** Integrate the witness and pair Fourier coefficients. Use the trace and operator norm duality to bound the resulting error by the known hopping strength and the fitted moment discrepancy.

**Prerequisites.** M03, M05, M14.

**Conceptual connection.** At exact data the witness already forces equality of projectors. At noisy data it bounds the integrated projector error.

**Sources.** [Moment fitting bridge](README.md#from-measured-moments-to-a-global-invariant) · [theory](../science/theory.md).

### M16 The gap controls variation

**Central question.** Why can a uniform error be inferred from an integrated one?

**Understanding target.** Connect the derivative of the occupied projector to the off-diagonal Sylvester equation between negative and positive subspaces. Track the hopping derivative scale and the gap in its solution bound.

**Prerequisites.** M03–M04, M14.

**Conceptual connection.** Lipschitz control gives a minimum neighborhood size for a large pointwise error.

**Sources.** [Theory](../science/theory.md).

### M17 Convex fitting with a mesh

**Central question.** How can the decoder search for a whole matrix field using only short experimental moments?

**Understanding target.** Use grid contractions with linear matrix inequalities, bound differences between neighboring values, and express each fitted Fourier coefficient as a linear function of the grid variables.

**Prerequisites.** M05, M15–M16.

**Conceptual connection.** A sufficiently fine mesh permits an interpolant of the unknown true projector and therefore supplies a feasible competitor.

**Sources.** [Moment fitting bridge](README.md#from-measured-moments-to-a-global-invariant) · [theory](../science/theory.md).

### M18 From integrated to uniform error

**Central question.** Which dimension-dependent step limits the tolerable covariance noise?

**Understanding target.** Combine the energy inequality with a Lipschitz neighborhood around any point of large error. Connect the two-dimensional neighborhood area to the sufficient precision scale at fixed band count.

**Prerequisites.** M14–M17.

**Conceptual connection.** The gap affects both the energy price of a wrong subspace and how tightly the mistake can be concentrated in momentum.

**Sources.** [Theory](../science/theory.md).

### M19 Thresholding and the Chern homotopy

**Central question.** How can a positive contraction certify a topological integer?

**Understanding target.** Threshold the trial eigenvalues at one half and follow the same threshold along the line segment from the true projector. Explain why the uniform error bound keeps this path gapped.

**Prerequisites.** M07, M09, M18.

**Conceptual connection.** The certificate rests on a homotopy of occupied spaces. Computing a representative integer on a mesh also requires a reliable discretization.

**Sources.** [Anchor §§2.1.4, 2.2.4](https://real.mtak.hu/64851/1/1509.02295.pdf#page=32) · [theory](../science/theory.md).

### M20 A disk valued fit for winding

**Central question.** How does the witness simplify for one scalar chiral phase?

**Understanding target.** Use a disk-valued fit, project the energy cost onto phase agreement, and keep its straight-line interpolation to the true unit phase away from zero.

**Prerequisites.** M08, M15–M18.

**Conceptual connection.** In one dimension a localized error occupies an arc, giving the scalar winding decoder a different sufficient precision scale.

**Sources.** [Theory](../science/theory.md).

### M21 Flat dimers separate winding and local data

**Central question.** What can the shortest-range scalar readout miss even at exact precision?

**Understanding target.** Compare the two flat chiral symbols with phase factors $`e^{± iRk}`$. Recover their occupied covariance harmonics and their opposite winding in the fixed convention.

**Prerequisites.** M05, M08, M10.

**Conceptual connection.** All shorter offsite blocks vanish for both models. Their different windings first become visible at the hopping span.

**Sources.** [Exact dimer example](README.md#an-exact-example-to-work-through) · [theory](../science/theory.md).

### M22 Reflection and dilation of a Chern band

**Central question.** How can the same spatial obstruction be built in two dimensions?

**Understanding target.** Start from a gapped Qi–Wu–Zhang model, compose its momentum map with an integer dilation and compare it to the reflected version. Track the oriented degree of each torus map.

**Prerequisites.** M03–M04, M09.

**Conceptual connection.** This construction changes the topological invariant and pushes the first offsite covariance harmonics to the prescribed lattice scale.

**Sources.** [Anchor §6.1, Eq. (6.1)](https://real.mtak.hu/64851/1/1509.02295.pdf#page=88) · [theory](../science/theory.md).

### M23 Indistinguishability on a single region

**Central question.** Why does equality of short moments rule out arbitrary allowed measurements?

**Understanding target.** Verify that the reflected Chern pair has equal onsite blocks and equal covariance restrictions to every region of diameter below $`R`$. Promote covariance equality to full marginal equality using the Gaussian promise.

**Prerequisites.** M10–M12, M21–M22.

**Conceptual connection.** Equality of every regional observation implies equality of the transcript under adaptive choices across preparations.

**Sources.** [Theory](../science/theory.md).

### M24 A matched radius with a separate shot cost

**Central question.** What follows when the constructive and impossibility results use the same readout model?

**Understanding target.** Combine the fit at $`R`$ with the two exact obstructions below $`R`$. Track the additional sample cost of estimating all required moments at the stated confidence and distinguish it from the optimal span.

**Prerequisites.** M11–M12, M19–M23.

**Conceptual connection.** A spatially sharp theorem can coexist with a sufficient copy bound whose optimal gap dependence remains open.

**Sources.** [Theory](../science/theory.md).

### M25 The sampled projector on a ring

**Central question.** What changes when a finite periodic system supplies only discrete momenta?

**Understanding target.** Replace the continuum Fourier integral by the finite average at the physical momenta. Derive how exact range-$`R`$ data still force equality of the occupied scalar phase at those points.

**Prerequisites.** M03, M15, M20.

**Conceptual connection.** Restricting the variational witness to the sampled ring leaves the continuum symbols between those momenta to be analyzed separately.

**Sources.** [Finite-ring theory](../science/finite-ring.md).

### M26 Exact recovery at four times the range

**Central question.** Why do enough momentum points identify the continuum winding?

**Understanding target.** For two symbols with equal sampled phases, count the sampled zeros of their imaginary cross-product, a trigonometric polynomial of degree at most $`2R`$. Use a relative antipode from a winding difference to require one additional zero.

**Prerequisites.** M08, M25.

**Conceptual connection.** The cross-product retains bounded trigonometric degree. This is the polynomial structure that makes sampled phase data analyzable.

**Sources.** [Finite-ring theory](../science/finite-ring.md).

### M27 Alias below the sampling threshold

**Central question.** How can two different continuum windings give the same entire finite-ring state?

**Understanding target.** Follow a simple unit-circle zero as it splits under opposite polynomial perturbations. The sampled phases stay equal. The splitting root changes the count inside the unit circle.

**Prerequisites.** M04, M08, M25–M26.

**Conceptual connection.** This obstruction concerns system size and survives access to the entire ring. Rescale the explicit three-momenta-per-range example to a common gap and hopping bound. Its two phases agree at the physical momenta despite different continuum windings.

**Sources.** [Finite-ring theory](../science/finite-ring.md) · [verification](../verification/README.md).

### M28 Robust ring inference

**Central question.** What does a small error in the discrete moments let us conclude?

**Understanding target.** Understand how the discrete energy inequality controls pairwise symbol disagreement. When the grid resolves the full cross-product, use the degree bound and Parseval. On smaller uniform grids, separate coefficients paired modulo the sample count. Show how a winding change forces the hidden envelope to vary within one cell, then compare its derivative bound with the amplitude demanded by the gap.

**Prerequisites.** M15, M25–M27.

**Conceptual connection.** A finite-ring feasibility guarantee controls ambiguity among compatible parents. The size, gap, and measurement precision jointly set its range of validity.

**Sources.** [Finite-ring theory](../science/finite-ring.md).

### M29 What the examples check

**Central question.** What can a finite verification tell us about the proofs?

**Understanding target.** Read the finite alias and reconstructed-topology checks with their parameter settings. Distinguish examples of an obstruction, solver feasibility and invariant extraction from the analytical statements that cover every allowed input.

**Prerequisites.** M17–M28.

**Conceptual connection.** Separating proof from check evidence clarifies which improvements need stronger statistics, numerical certification or broader physical assumptions.

**Sources.** [Verification](../verification/README.md) · [theory](../science/theory.md).

### M30 Topology from short correlations

**Central question.** How do the mechanism, converse and finite-system qualification fit together?

**Understanding target.** Explain why the parent interaction range sets the sharp spatial reach, how gap-conditioned precision turns moment agreement into topology, and when discrete momenta can hide the continuum scalar winding.

**Prerequisites.** M12–M29.

**Conceptual connection.** Spatial reach, statistical precision and finite system size are distinct resources. The theory states which one each construction or counterexample uses.

**Sources.** [Continuum theory](../science/theory.md) · [finite-ring theory](../science/finite-ring.md) · [verification](../verification/README.md).
