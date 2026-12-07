# Local Correlation Topology

**The hopping range is the sharp measurement radius for band topology.**

Consider an unknown gapped, translation-invariant free-fermion Hamiltonian with hopping range $`R`$. Its ground-state two-point correlations at separations up to $`R`$ suffice to certify the Chern number in two dimensions or the winding number of a scalar chiral chain. The decoder needs bounds on the gap, hopping strength and range. Each measurement uses one chosen region of a fresh ground-state preparation.

| Question | Result |
| --- | --- |
| How far apart must the measured modes be? | Separation through the hopping range suffices. At a shorter radius, gapped models with different topology can give identical outcomes for every measurement within one allowed region. |
| How accurately must their correlations be measured? | For a fixed band count, the two-dimensional certificate tolerates errors below a constant times $`(\Delta/J)^3/R^2`$. A range-one example requires at least order $`(J/\Delta)^2`$ preparations at fixed confidence. |
| Can finite chains hide bulk winding? | For a scalar chiral chain, exact moments on $`4R`$ distinct momenta determine winding. A specified gap can lower that sufficient size on a uniform ring. Explicit fixed-gap parents already hide winding on a $`3R`$ ring. |

Here $`\Delta`$ is a lower bound on the single-particle half-gap and $`J`$ bounds the sum of the hopping matrix norms. The exact spatial converse applies even at a fixed positive gap-to-strength ratio. On a uniform ring with $`2R\lt N\le4R`$, put $`g=\Delta/J`$. The [finite-ring certificate](science/finite-ring.md#a-robust-separation-on-the-uniform-ring) tolerates a positive moment error when $`g^2>\pi(4R-N)/(2N)`$. The [fixed-gap aliases](science/finite-ring.md#identical-ring-states-at-a-fixed-gap) show where access to the full finite Gaussian state is insufficient.

## Certify topology from short correlations

1. Measure occupations and the real and imaginary hopping quadratures through the hopping range.
2. Fit a momentum-space matrix interpolant whose values lie between zero and the identity. Impose the measured Fourier moments and a Lipschitz bound from the gap promise.
3. Threshold the fitted matrix at one half and compute its Chern number. A bound from the ground-state energy shows that the resulting projector is continuously deformable to the occupied-band projector.

The energy comparison pairs the Hamiltonian with the covariance. Hopping terms beyond the supplied range vanish, so the energy argument uses only measured moments. The spectral gap penalizes changes to the projector, and the Lipschitz bound prevents those changes from concentrating at a single momentum.

## Read the science

| Topic | Source |
| --- | --- |
| Convex reconstruction, exact locality converse, and finite-device error | [Chern number from short correlations](science/theory.md) |
| Ground-state phases, gap-conditioned ring size, and noisy moments | [Scalar chiral winding](science/finite-ring.md) |
| Measurement costs and indistinguishability near a phase transition | [Measurement precision](science/precision.md) |
| Prior static markers, Hamiltonian learning, and Gaussian readout | [Related work](references/RELATED_WORK.md) |

## Learn and reproduce

Start with [the topological-insulator bridge](learning/README.md) and its [30 milestones](learning/MILESTONES.md). The [reading map](llms.txt) gives routes by problem and prerequisite.

From the repository root, install the [verification dependencies](verification/requirements.txt) and run

```bash
python -m pip install -r verification/requirements.txt
python verification/run_all.py
```

The [verification guide](verification/README.md) explains the scalar decoder, its rational certificate checks and the finite-ring and two-dimensional alias examples. The general two-dimensional decoder and curvature rounding rule are established analytically.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
