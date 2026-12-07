import json

import numpy as np


def ring_alias(radius, dilation=1):
    sample_count = (4 * radius - 1) * dilation
    z = np.exp(2j * np.pi * dilation * np.arange(sample_count) / sample_count)
    epsilon = 1 / (400 * radius)
    base = (1 + z) * (z ** (2 * radius - 1) - 2)
    perturbation = epsilon * (1 - 2 * z ** (2 * radius))
    positive = base + perturbation
    negative = base - perturbation
    error = np.max(abs(positive / abs(positive) - negative / abs(negative)))
    dense = np.exp(2j * np.pi * np.arange(128 * sample_count) / (128 * sample_count))
    dense_base = (1 + dense) * (dense ** (2 * radius - 1) - 2)
    dense_perturbation = epsilon * (1 - 2 * dense ** (2 * radius))
    assert np.min(abs(dense_base + dense_perturbation)) >= epsilon / 2
    assert np.min(abs(dense_base - dense_perturbation)) >= epsilon / 2
    counts = []
    for sign in (1, -1):
        polynomial = np.zeros(2 * radius + 1)
        polynomial[0] -= 2
        polynomial[1] -= 2
        polynomial[2 * radius - 1] += 1
        polynomial[2 * radius] += 1
        polynomial[0] += sign * epsilon
        polynomial[2 * radius] -= sign * 2 * epsilon
        assert np.sum(abs(polynomial)) <= 7
        inner_roots = np.count_nonzero(abs(np.polynomial.polynomial.polyroots(polynomial)) < 1)
        counts.append((int(inner_roots) - radius) * dilation)
    assert error < 1e-12 and counts == [-radius * dilation, (1 - radius) * dilation]
    return [radius * dilation, sample_count, float(error), counts]


def qwz_projectors(radius, orientation, size):
    angle = 2 * np.pi * radius * np.arange(size) / size
    x = orientation * np.sin(angle)[:, None]
    y = np.sin(angle)[None, :]
    z = -1.0 + np.cos(angle)[:, None] + np.cos(angle)[None, :]
    hamiltonian = np.empty((size, size, 2, 2), dtype=complex)
    hamiltonian[..., 0, 0] = z
    hamiltonian[..., 0, 1] = x - 1j * y
    hamiltonian[..., 1, 0] = x + 1j * y
    hamiltonian[..., 1, 1] = -z
    _, eigenvectors = np.linalg.eigh(hamiltonian)
    occupied = eigenvectors[..., 0]
    return occupied[..., :, None] * occupied[..., None, :].conj(), occupied


def chern(occupied):
    x_links = np.sum(occupied.conj() * np.roll(occupied, -1, axis=0), axis=-1)
    y_links = np.sum(occupied.conj() * np.roll(occupied, -1, axis=1), axis=-1)
    plaquettes = x_links * np.roll(y_links, -1, axis=0) / (np.roll(x_links, -1, axis=1) * y_links)
    return round(np.sum(np.angle(plaquettes)) / (2 * np.pi))


def chern_alias(radius):
    size = 24 * radius
    left, left_occupied = qwz_projectors(radius, 1, size)
    right, right_occupied = qwz_projectors(radius, -1, size)
    low = np.arange(1 - radius, radius)
    difference = np.fft.fft2(left - right, axes=(0, 1)) / size**2
    error = np.max(abs(difference[np.ix_(low, low)]))
    indices = [chern(left_occupied), chern(right_occupied)]
    assert error < 1e-12 and indices[0] == -indices[1] and abs(indices[0]) == radius**2
    return [radius, float(error), indices]


if __name__ == "__main__":
    print(json.dumps({
        "finite_ring_aliases": [ring_alias(radius) for radius in range(1, 13)],
        "chern_aliases": [chern_alias(radius) for radius in range(1, 9)],
    }, indent=2))
