"""Fit and independently certify a scalar chiral winding from short moments."""

from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from math import factorial

import numpy as np
from scipy import sparse
from scipy.optimize import linprog


PI_LOWER = Fraction(3141592653589793, 10**15)
PI_UPPER = Fraction(3141592653589794, 10**15)
PI_WIDTH = PI_UPPER - PI_LOWER
TRIG_ERROR = PI_UPPER**25 / factorial(25) + PI_WIDTH
SINC_ERROR = PI_UPPER**25 / factorial(26) + PI_WIDTH
MOMENT_COMPONENT_ERROR = 2 * TRIG_ERROR + 6 * SINC_ERROR
TAYLOR_TERMS = 13


@dataclass(frozen=True)
class WindingCertificate:
    winding: int
    fit_error_upper_bound: Fraction
    total_error_limit: Fraction


def _data(moments, radius):
    if not isinstance(radius, int) or radius < 1:
        raise ValueError("radius must be a positive integer")
    frequencies = np.arange(-radius, radius + 1)
    if set(moments) != set(frequencies):
        raise ValueError("supply every moment from -radius through radius")
    measured = np.asarray([moments[r] for r in frequencies], dtype=complex)
    if not np.all(np.isfinite(measured)):
        raise ValueError("moments must be finite")
    return frequencies, measured


def _validate_mesh(mesh_size, radius):
    if not isinstance(mesh_size, int) or mesh_size < 2 * radius + 1:
        raise ValueError("mesh size must be an integer of at least 2*radius + 1")


def fit_moments(moments, radius, slope_bound, mesh_size, sides=64):
    """Return vertices of a feasible polygon candidate using a linear program."""
    frequencies, measured = _data(moments, radius)
    _validate_mesh(mesh_size, radius)
    slope_bound = float(slope_bound)
    if not np.isfinite(slope_bound) or slope_bound <= 0:
        raise ValueError("slope_bound must be finite and positive")
    if not isinstance(sides, int) or sides < 4 or sides % 2:
        raise ValueError("sides must be an even integer of at least four")

    phase = 2 * np.pi * np.arange(sides) / sides
    directions = np.column_stack([np.cos(phase), np.sin(phase)])
    inner_radius = (1 - 1e-6) * np.cos(np.pi / sides)
    vertices = np.arange(mesh_size)
    identity = sparse.eye(mesh_size, format="csr")
    steps = sparse.coo_matrix(
        (
            np.r_[-np.ones(mesh_size), np.ones(mesh_size)],
            (np.r_[vertices, vertices], np.r_[vertices, (vertices + 1) % mesh_size]),
        ),
        shape=(mesh_size, mesh_size),
    ).tocsr()

    def polygon_constraints(operator):
        return sparse.hstack(
            [
                sparse.kron(directions[:, 0, None], operator),
                sparse.kron(directions[:, 1, None], operator),
                sparse.csr_matrix((sides * mesh_size, 1)),
            ],
            format="csr",
        )

    # The periodic hat interpolation has Fourier multiplier sinc(r / mesh_size)^2.
    phases = np.exp(-2j * np.pi * frequencies[:, None] * vertices / mesh_size)
    kernel = np.sinc(frequencies / mesh_size)[:, None] ** 2 * phases / mesh_size
    real_part = np.column_stack([kernel.real, -kernel.imag])
    imag_part = np.column_stack([kernel.imag, kernel.real])
    rows = (
        directions[None, :, 0, None] * real_part[:, None]
        + directions[None, :, 1, None] * imag_part[:, None]
    )
    bound = measured.real[:, None] * directions[:, 0] + measured.imag[:, None] * directions[:, 1]
    rows = rows.reshape(-1, 2 * mesh_size)
    residual = sparse.csr_matrix(np.column_stack([rows, -np.ones(len(rows))]))
    constraints = sparse.vstack(
        [polygon_constraints(identity), polygon_constraints(steps), residual],
        format="csr",
    )
    limits = np.r_[
        np.full(sides * mesh_size, inner_radius),
        np.full(sides * mesh_size, inner_radius * slope_bound * 2 * np.pi / mesh_size),
        bound.ravel(),
    ]
    result = linprog(
        np.r_[np.zeros(2 * mesh_size), 1],
        A_ub=constraints,
        b_ub=limits,
        bounds=[(None, None)] * (2 * mesh_size) + [(0, None)],
        method="highs",
        options={"primal_feasibility_tolerance": 1e-9},
    )
    if not result.success:
        raise RuntimeError(f"moment fitting failed ({result.message})")
    return result.x[:mesh_size] + 1j * result.x[mesh_size : 2 * mesh_size]


def _exact_complex(value):
    return Fraction(float(value.real)), Fraction(float(value.imag))


@lru_cache(maxsize=4096)
def _phase_series(turns):
    # The caller supplies a rational number of turns in [-1/2, 1/2].
    # Taylor remainders and the known bounds on π give TRIG_ERROR.
    x = 2 * PI_LOWER * turns
    cosine = sum((-1) ** j * x ** (2 * j) / factorial(2 * j) for j in range(TAYLOR_TERMS))
    sine = sum((-1) ** j * x ** (2 * j + 1) / factorial(2 * j + 1) for j in range(TAYLOR_TERMS))
    return cosine, sine


def _moment_series(vertices, frequency):
    mesh_size = len(vertices)
    if frequency == 0:
        return (
            sum(x for x, _ in vertices) / mesh_size,
            sum(y for _, y in vertices) / mesh_size,
        )

    real, imaginary = Fraction(0), Fraction(0)
    for index, (x, y) in enumerate(vertices):
        turn = (-frequency * index) % mesh_size
        if 2 * turn > mesh_size:
            turn -= mesh_size
        cosine, sine = _phase_series(Fraction(turn, mesh_size))
        real += x * cosine - y * sine
        imaginary += x * sine + y * cosine
    argument = PI_LOWER * Fraction(frequency, mesh_size)
    sinc = sum(
        (-1) ** j * argument ** (2 * j) / factorial(2 * j + 1)
        for j in range(TAYLOR_TERMS)
    )
    # Each exact DFT component has absolute value ≤1. Its approximation
    # differs by at most 2*TRIG_ERROR. The sinc-squared error is ≤3*SINC_ERROR.
    weight = sinc**2 / mesh_size
    return weight * real, weight * imaginary


def _winding(vertices):
    winding = 0
    for (ax, ay), (bx, by) in zip(vertices, vertices[1:] + vertices[:1]):
        determinant = ax * by - ay * bx
        if determinant == 0 and ax * bx + ay * by <= 0:
            raise ValueError("the candidate polygon touches the origin")
        if ay <= 0 < by and determinant > 0:
            winding += 1
        if by <= 0 < ay and determinant < 0:
            winding -= 1
    return winding


def certify_winding(nodes, moments, radius, budget, gap, data_error):
    """Validate a polygon and return its winding under the parent and data promises.

    The coefficients in moments and nodes are complex numbers treated as their exact
    binary64 representatives. The parent and data-error bounds are exact rationals
    or are interpreted as the exact binary64 values supplied by the caller.
    """
    frequencies, measured = _data(moments, radius)
    mesh_size = len(nodes)
    _validate_mesh(mesh_size, radius)
    budget, gap, data_error = map(Fraction, (budget, gap, data_error))
    if not 0 < gap <= budget or data_error < 0:
        raise ValueError("require 0 < gap <= budget and nonnegative data_error")
    nodes = np.asarray(nodes, dtype=complex)
    if nodes.shape != (mesh_size,) or not np.all(np.isfinite(nodes)):
        raise ValueError("nodes must be a finite one-dimensional complex vector")
    vertices = [_exact_complex(node) for node in nodes]
    slope_bound = radius * budget / gap
    edge_limit_squared = (PI_LOWER * 2 * slope_bound / mesh_size) ** 2

    for (ax, ay), (bx, by) in zip(vertices, vertices[1:] + vertices[:1]):
        if ax**2 + ay**2 > 1:
            raise ValueError("candidate violates the unit-disk constraint")
        if (bx - ax) ** 2 + (by - ay) ** 2 > edge_limit_squared:
            raise ValueError("candidate exceeds the Lipschitz bound")

    residual = Fraction(0)
    for frequency, value in zip(frequencies, measured):
        real, imaginary = _moment_series(vertices, int(frequency))
        target_real, target_imaginary = _exact_complex(value)
        # The componentwise absolute-error sum bounds complex modulus.
        upper_bound = abs(real - target_real) + abs(imaginary - target_imaginary)
        residual = max(residual, upper_bound + 2 * MOMENT_COMPONENT_ERROR)
    error_limit = gap / (32 * PI_UPPER * budget * slope_bound)
    if data_error + residual >= error_limit:
        raise ValueError("moment errors exceed the sufficient winding-certificate limit")

    return WindingCertificate(
        winding=_winding(vertices),
        fit_error_upper_bound=residual,
        total_error_limit=error_limit,
    )
