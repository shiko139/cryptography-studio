"""Validation helpers for Cryptography Studio."""

from __future__ import annotations

import math

VALID_AFFINE_A_VALUES: tuple[int, ...] = (1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25)


def is_prime(n: int) -> bool:
    """Return True if integer n is prime using deterministic 6k +/- 1 trial division."""
    if isinstance(n, bool) or not isinstance(n, int):
        return False
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    limit = math.isqrt(n)
    i = 5
    while i <= limit:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def validate_modulus(m: int, min_value: int = 2, name: str = "Modulus m") -> None:
    """Validate that modulus m is an integer >= min_value."""
    if isinstance(m, bool) or not isinstance(m, int):
        raise ValueError(f"{name} must be an integer.")
    if m < min_value:
        raise ValueError(f"{name} must be at least {min_value} (got {m}).")


def validate_affine_key(a: int, b: int) -> None:
    """Validate Affine cipher keys (a, b) with an educational error message."""
    if isinstance(a, bool) or not isinstance(a, int):
        raise ValueError("Multiplier 'a' must be an integer.")
    if isinstance(b, bool) or not isinstance(b, int):
        raise ValueError("Shift 'b' must be an integer.")

    g = math.gcd(a, 26)
    if g != 1:
        valid_str = ", ".join(str(v) for v in VALID_AFFINE_A_VALUES)
        raise ValueError(
            f"Invalid Affine key: gcd({a}, 26) = {g} != 1. "
            f"Because {a} and 26 share a common factor ({g}), 'a' has no modular "
            f"inverse modulo 26. This causes multiple plaintext letters to map "
            f"to the same ciphertext letter (a collision), making unique "
            f"decryption impossible. Valid values of 'a' modulo 26 are: {valid_str}."
        )


def validate_rsa_params(p: int, q: int, e: int) -> tuple[int, int]:
    """Validate RSA parameters (p, q, e) and return (n, phi_n)."""
    for label, val in (("p", p), ("q", q), ("e", e)):
        if isinstance(val, bool) or not isinstance(val, int):
            raise ValueError(f"RSA parameter '{label}' must be an integer.")

    if not is_prime(p):
        raise ValueError(
            f"Invalid p = {p}: p must be a prime number so that "
            f"phi(n) = (p - 1)(q - 1) holds."
        )
    if not is_prime(q):
        raise ValueError(
            f"Invalid q = {q}: q must be a prime number so that "
            f"phi(n) = (p - 1)(q - 1) holds."
        )
    if p == q:
        raise ValueError(
            f"Invalid primes: p and q must be distinct (got p = q = {p}). "
            f"If p = q, n = p^2 is trivial to factor and phi(n) would be p(p - 1)."
        )

    n = p * q
    phi_n = (p - 1) * (q - 1)

    if not (1 < e < phi_n):
        raise ValueError(
            f"Invalid public exponent e = {e}: e must satisfy 1 < e < phi(n) = {phi_n}."
        )

    g = math.gcd(e, phi_n)
    if g != 1:
        raise ValueError(
            f"Invalid public exponent e = {e}: gcd({e}, {phi_n}) = {g} != 1. "
            f"The exponent e must be coprime to phi(n) = {phi_n} so that a unique "
            f"private exponent d with e*d ≡ 1 (mod {phi_n}) exists."
        )

    return n, phi_n
