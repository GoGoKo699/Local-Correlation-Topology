"""Run numerical obstruction checks and exact certificates for fitted winding."""

from fractions import Fraction

import numpy as np

from aliases import chern_alias, ring_alias
from decoder import certify_winding, fit_moments
from finite_ring import check_finite_ring


def flat_winding_example(radius, winding):
    # For q(k)=exp(i*winding*k), the phase symbol is exactly q.
    # The bounded data perturbation represents a measured moment.
    moments = {frequency: complex(frequency == winding) for frequency in range(-radius, radius + 1)}
    perturbed_frequency = -winding if winding else 1
    moments[perturbed_frequency] += 0.00005j
    data_error = Fraction(1, 19_000)
    nodes = fit_moments(moments, radius, slope_bound=radius, mesh_size=96)
    certificate = certify_winding(nodes, moments, radius, budget=1, gap=1, data_error=data_error)
    if certificate.winding != winding:
        raise AssertionError(f"recovered winding {certificate.winding}, expected {winding}")
    print(
        f"  radius={radius}, winding={certificate.winding:+d}, "
        f"certified total moment error ≤ {float(certificate.fit_error_upper_bound + data_error):.6g}, "
        f"sufficient limit {float(certificate.total_error_limit):.6g}"
    )


def dispersive_example():
    # For q(k)=e^(ik)+a, expand (1+a*e^(-ik))^(1/2) and
    # (1+a*e^(ik))^(-1/2). Each binomial coefficient has modulus ≤1.
    a, order = Fraction(1, 4), 20

    def binomial_series(exponent):
        terms = [Fraction(1)]
        for n in range(1, order + 1):
            terms.append(terms[-1] * (exponent - n + 1) * a / n)
        return terms

    numerator = binomial_series(Fraction(1, 2))
    denominator = binomial_series(Fraction(-1, 2))
    series = {frequency: Fraction(0) for frequency in (-1, 0, 1)}
    for i, negative_harmonic in enumerate(numerator):
        for j, positive_harmonic in enumerate(denominator):
            frequency = 1 - i + j
            if frequency in series:
                series[frequency] += negative_harmonic * positive_harmonic
    moments = {frequency: complex(value) for frequency, value in series.items()}
    rounding = max(abs(Fraction(value.real) - series[r]) for r, value in moments.items())
    data_error = rounding + 2 * a ** (order + 1) / (1 - a) ** 2
    nodes = fit_moments(moments, radius=1, slope_bound=Fraction(5, 3), mesh_size=96)
    certificate = certify_winding(
        nodes, moments, radius=1, budget=1 + a, gap=1 - a, data_error=data_error
    )
    if certificate.winding != 1:
        raise AssertionError(f"dispersive chain winding {certificate.winding}, expected 1")
    print(
        "  dispersive radius=1, winding=+1, "
        f"certified total moment error ≤ {float(certificate.fit_error_upper_bound + data_error):.6g}, "
        f"sufficient limit {float(certificate.total_error_limit):.6g}"
    )


def rejection_examples():
    moments = {-1: 0j, 0: 0j, 1: 1 + 0j}
    nodes = fit_moments(moments, radius=1, slope_bound=1, mesh_size=48)
    for label, candidate, data_error, expected in [
        ("contractivity", 2 + nodes, 0, "unit-disk"),
        ("slope", nodes * (-1) ** np.arange(len(nodes)), 0, "Lipschitz"),
        ("poor fit", np.zeros_like(nodes), 0, "moment errors"),
        ("underresolved data", nodes, 1, "moment errors"),
    ]:
        try:
            certify_winding(candidate, moments, 1, budget=1, gap=1, data_error=data_error)
        except ValueError as error:
            if expected not in str(error):
                raise AssertionError(f"wrong reason for rejecting {label}") from error
        else:
            raise AssertionError(f"accepted invalid certificate for {label}")


def main():
    print("Certified scalar winding from short measured moments")
    for radius, winding in [(1, 0), (1, 1), (1, -1), (2, 2)]:
        flat_winding_example(radius, winding)
    dispersive_example()
    rejection_examples()
    print("  four invalid certificates rejected")
    ring_results = [ring_alias(radius) for radius in range(1, 13)]
    print(
        f"Finite ring obstruction for radii 1–12: "
        f"largest phase discrepancy {max(result[2] for result in ring_results):.3g}"
    )
    dilated = ring_alias(5, dilation=3)
    print(
        f"  dilated alias at radius={dilated[0]}, N={dilated[1]}, "
        f"windings={dilated[3]}"
    )
    check_finite_ring()
    chern_results = [chern_alias(radius) for radius in range(1, 9)]
    print(
        f"Chern shorter-radius obstruction for radii 1–8: "
        f"largest covariance discrepancy {max(result[1] for result in chern_results):.3g}"
    )


if __name__ == "__main__":
    main()
