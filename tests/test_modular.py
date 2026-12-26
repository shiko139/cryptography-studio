"""Unit tests for the Modular Arithmetic Toolkit module."""

import pytest

from modules.modular_arithmetic import (
    compute_lcm,
    euclidean_gcd,
    euler_totient,
    extended_gcd,
    modular_inverse,
    solve_linear_congruence,
)


def test_euclidean_gcd_standard_and_edge_cases():
    res = euclidean_gcd(252, 198)
    assert res["gcd"] == 18
    assert len(res["steps"]) >= 3

    assert euclidean_gcd(0, 15)["gcd"] == 15
    assert euclidean_gcd(-24, 36)["gcd"] == 12
    assert euclidean_gcd(0, 0)["gcd"] == 0


def test_compute_lcm_standard_and_zero():
    res = compute_lcm(12, 18)
    assert res["gcd"] == 6
    assert res["lcm"] == 36

    zero_res = compute_lcm(0, 12)
    assert zero_res["lcm"] == 0
    assert compute_lcm(0, 0)["lcm"] == 0
    assert compute_lcm(-8, 12)["lcm"] == 24


def test_extended_gcd_bezout_identity():
    for a, b in [(17, 3120), (55, 89), (-35, 15), (120, -23), (0, 7)]:
        res = extended_gcd(a, b)
        assert a * res["x"] + b * res["y"] == res["gcd"]


def test_modular_inverse_exists_and_fails():
    inv_rsa = modular_inverse(17, 3120)
    assert inv_rsa["exists"] is True
    assert inv_rsa["inverse"] == 2753
    assert (17 * 2753) % 3120 == 1

    inv_affine = modular_inverse(5, 26)
    assert inv_affine["exists"] is True
    assert inv_affine["inverse"] == 21

    inv_neg = modular_inverse(-5, 26)
    assert inv_neg["exists"] is True
    assert (-5 * inv_neg["inverse"]) % 26 == 1

    inv_fail = modular_inverse(6, 26)
    assert inv_fail["exists"] is False
    assert inv_fail["inverse"] is None
    assert inv_fail["gcd"] == 2

    with pytest.raises(ValueError):
        modular_inverse(3, 1)


def test_linear_congruence_all_cases():
    # Textbook example: 55x ≡ 34 (mod 89) -> x ≡ 88 (mod 89)
    res = solve_linear_congruence(55, 34, 89)
    assert res["has_solution"] is True
    assert res["num_solutions"] == 1
    assert res["solutions"] == [88]

    # Multiple solutions: 6x ≡ 10 (mod 14) -> gcd=2 divides 10 -> 2 solutions: [4, 11]
    mult = solve_linear_congruence(6, 10, 14)
    assert mult["has_solution"] is True
    assert mult["num_solutions"] == 2
    assert mult["solutions"] == [4, 11]

    # No solution: 6x ≡ 5 (mod 14) -> gcd=2 does not divide 5
    none_res = solve_linear_congruence(6, 5, 14)
    assert none_res["has_solution"] is False
    assert none_res["solutions"] == []

    # Degenerate all-solutions case: 0x ≡ 0 (mod 5)
    all_res = solve_linear_congruence(0, 0, 5)
    assert all_res["has_solution"] is True
    assert all_res["solutions"] == [0, 1, 2, 3, 4]


def test_euler_totient_cases():
    assert euler_totient(1)["phi"] == 1
    assert euler_totient(13)["phi"] == 12
    assert euler_totient(13)["classification"] == "prime"

    rsa_n = euler_totient(3233)
    assert rsa_n["phi"] == 3120
    assert rsa_n["classification"] == "rsa_semiprime"

    rsa_n2 = euler_totient(2537)
    assert rsa_n2["phi"] == 2436

    comp = euler_totient(36)
    assert comp["phi"] == 12
    assert comp["coprimes"] is not None
    assert len(comp["coprimes"]) == 12

    with pytest.raises(ValueError):
        euler_totient(0)
