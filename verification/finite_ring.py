"""Finite-grid diagnostics for the scalar chiral winding theorem."""

import numpy as np


def _circle(count):
    return 2 * np.pi * np.arange(count) / count


def _phase(values):
    return values / np.abs(values)


def _winding(values):
    increments = np.angle(np.roll(values, -1) / values)
    return round(np.sum(increments) / (2 * np.pi))


def _check_alias_split():
    rng = np.random.default_rng(193)
    fine = _circle(257)
    count = 0
    for radius in (1, 3, 7):
        frequencies = np.arange(-2 * radius, 2 * radius + 1)
        fine_harmonics = np.exp(1j * np.outer(fine, frequencies))
        for size in range(2 * radius + 1, 4 * radius + 1):
            grid = _circle(size)
            grid_harmonics = np.exp(1j * np.outer(grid, frequencies))
            coefficients = rng.normal(size=len(frequencies)) + 1j * rng.normal(size=len(frequencies))
            coefficients = (coefficients + coefficients[::-1].conj()) / 2

            visible = np.empty_like(coefficients)
            for residue in range(size):
                frequency_class = frequencies % size == residue
                visible[frequency_class] = np.mean(coefficients[frequency_class])
            invisible = coefficients - visible
            grid_values = grid_harmonics @ coefficients
            assert np.allclose(grid_harmonics @ invisible, 0, atol=1e-12)
            assert np.sum(np.abs(invisible)) <= np.sum(np.abs(coefficients)) + 1e-12
            assert np.sum(np.abs(visible)) <= np.linalg.norm(grid_values) + 1e-12

            upper = frequencies >= size - 2 * radius
            envelope_frequencies = frequencies[upper] - size / 2
            envelope_harmonics = np.exp(1j * np.outer(fine, envelope_frequencies))
            envelope = 2j * (envelope_harmonics @ invisible[upper])
            assert np.allclose(envelope.imag, 0, atol=1e-12)
            assert np.allclose(
                np.sin(size * fine / 2) * envelope,
                fine_harmonics @ invisible,
                atol=1e-12,
            )
            count += 1
    return count


def _check_fixed_gap_alias(radius):
    def symbols(k):
        w = np.exp(1j * radius * k)
        return -2 - 3 * w.conj(), -1 + 3 * (w - w.conj())

    size = 3 * radius
    p, q = symbols(_circle(size))
    multiplier = np.where(np.arange(size) % 3 == 0, 1 / 5, 2)
    assert np.allclose(q, multiplier * p, atol=1e-12)
    discrepancy = float(np.max(np.abs(_phase(p) - _phase(q))))
    dense_p, dense_q = symbols(_circle(96 * radius))
    assert min(np.min(np.abs(dense_p)), np.min(np.abs(dense_q))) >= 1 - 1e-12
    assert (_winding(dense_p), _winding(dense_q)) == (-radius, 0)
    return discrepancy


def _check_positive_margin():
    radius, size = 4, 14
    gap_ratio = 1 / 2
    margin = gap_ratio**2 - np.pi * (4 * radius - size) / (2 * size)
    threshold = margin**2 / (2 * size)
    assert margin > 0 and size < 4 * radius

    grid = _circle(size)
    dense = _circle(96 * radius)
    offset = 1e-5
    measured = np.exp(1j * radius * grid)
    candidate = _phase(measured + offset)
    extraction = np.exp(-1j * np.outer(np.arange(-radius, radius + 1), grid))
    discrepancy = float(np.max(np.abs(extraction @ (candidate - measured))) / size)
    assert discrepancy < threshold
    assert _winding(np.exp(1j * radius * dense) + offset) == radius
    return discrepancy, threshold


def check_finite_ring():
    count = _check_alias_split()
    gap_alias_max = max(_check_fixed_gap_alias(radius) for radius in (1, 2, 7, 12))
    discrepancy, threshold = _check_positive_margin()
    print(f"  Fourier split verified on {count} odd and even grids")
    print(f"  fixed-gap alias, ratio 1/7: largest phase discrepancy {gap_alias_max:.3g}")
    print(
        "  positive margin at N=14, R=4, gap ratio 1/2: "
        f"moment discrepancy {discrepancy:.3g} below {threshold:.3g}"
    )
