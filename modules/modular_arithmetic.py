"""Modular arithmetic toolkit: GCD, LCM, Extended GCD, Inverse, Linear Congruence, Euler Totient."""

from __future__ import annotations

import math
from typing import Any

from utils.validation import validate_modulus


def _ensure_int(val: Any, name: str) -> int:
    if isinstance(val, bool) or not isinstance(val, int):
        raise ValueError(f"{name} must be an integer.")
    return val


def euclidean_gcd(a: int, b: int) -> dict[str, Any]:
    """Compute gcd(a, b) using the Euclidean Algorithm and record all division steps."""
    a = _ensure_int(a, "a")
    b = _ensure_int(b, "b")

    abs_a, abs_b = abs(a), abs(b)
    if abs_a == 0 and abs_b == 0:
        return {
            "a": a,
            "b": b,
            "gcd": 0,
            "steps": [],
            "explanation": "By convention, gcd(0, 0) = 0 because every integer divides 0.",
        }

    x, y = abs_a, abs_b
    steps: list[dict[str, Any]] = []
    step_num = 1

    while y != 0:
        q = x // y
        r = x % y
        steps.append(
            {
                "step": step_num,
                "dividend": x,
                "divisor": y,
                "quotient": q,
                "remainder": r,
                "equation": f"{x} = {y} × {q} + {r}",
            }
        )
        x, y = y, r
        step_num += 1

    if a == 0 or b == 0:
        explanation = (
            f"Since one input is 0, gcd({a}, {b}) = |{b if a == 0 else a}| = {x}."
        )
    else:
        explanation = (
            f"The last non-zero remainder is {x}, so gcd({a}, {b}) = {x}."
            + (
                f" Because gcd({a}, {b}) = 1, the numbers are coprime (relatively prime)."
                if x == 1
                else ""
            )
        )

    return {
        "a": a,
        "b": b,
        "gcd": x,
        "steps": steps,
        "explanation": explanation,
    }


def compute_lcm(a: int, b: int) -> dict[str, Any]:
    """Compute lcm(a, b) = |a * b| / gcd(a, b), handling zero safely."""
    a = _ensure_int(a, "a")
    b = _ensure_int(b, "b")

    gcd_info = euclidean_gcd(a, b)
    g = gcd_info["gcd"]

    if a == 0 or b == 0:
        return {
            "a": a,
            "b": b,
            "gcd": g,
            "lcm": 0,
            "formula": "lcm(a, b) = 0 when a = 0 or b = 0",
            "gcd_steps": gcd_info["steps"],
            "explanation": (
                f"Because {'a = 0' if a == 0 else ''}"
                f"{' and ' if a == 0 and b == 0 else ''}"
                f"{'b = 0' if b == 0 else ''}, "
                f"lcm({a}, {b}) = 0 (no division by gcd is performed)."
            ),
        }

    abs_prod = abs(a * b)
    lcm_val = abs_prod // g
    return {
        "a": a,
        "b": b,
        "gcd": g,
        "lcm": lcm_val,
        "formula": f"lcm({a}, {b}) = |{a} × {b}| / gcd({a}, {b}) = {abs_prod} / {g} = {lcm_val}",
        "gcd_steps": gcd_info["steps"],
        "explanation": (
            f"First compute gcd({a}, {b}) = {g} using the Euclidean Algorithm. "
            f"Then divide |{a} × {b}| = {abs_prod} by {g} to obtain lcm({a}, {b}) = {lcm_val}."
        ),
    }


def extended_gcd(a: int, b: int) -> dict[str, Any]:
    """Compute (g, x, y) such that a*x + b*y = g = gcd(|a|, |b|).

    Records full tabular Extended Euclidean Algorithm steps and backward substitution.
    """
    a = _ensure_int(a, "a")
    b = _ensure_int(b, "b")

    sign_a = -1 if a < 0 else 1
    sign_b = -1 if b < 0 else 1
    abs_a, abs_b = abs(a), abs(b)

    if abs_a == 0 and abs_b == 0:
        return {
            "a": a,
            "b": b,
            "gcd": 0,
            "x": 0,
            "y": 0,
            "steps": [],
            "back_substitution": [],
            "bezout_equation": "0 × 0 + 0 × 0 = 0",
            "explanation": "Both inputs are 0, so gcd(0, 0) = 0 with x = 0, y = 0.",
        }

    old_r, r = abs_a, abs_b
    old_s, s = 1, 0
    old_t, t = 0, 1

    steps: list[dict[str, Any]] = [
        {
            "step": 0,
            "q": "—",
            "r": old_r,
            "s": old_s,
            "t": old_t,
            "equation": f"Initial row: {old_r} = {abs_a}({old_s}) + {abs_b}({old_t})",
        },
        {
            "step": 1,
            "q": "—",
            "r": r,
            "s": s,
            "t": t,
            "equation": f"Initial row: {r} = {abs_a}({s}) + {abs_b}({t})",
        },
    ]

    division_history: list[tuple[int, int, int, int]] = []
    step_num = 2
    while r != 0:
        q = old_r // r
        new_r = old_r - q * r
        new_s = old_s - q * s
        new_t = old_t - q * t
        division_history.append((old_r, r, q, new_r))
        steps.append(
            {
                "step": step_num,
                "q": str(q),
                "r": new_r,
                "s": new_s,
                "t": new_t,
                "equation": f"{old_r} = {r} × {q} + {new_r}  →  {new_r} = {abs_a}({new_s}) + {abs_b}({new_t})",
            }
        )
        old_r, r = r, new_r
        old_s, s = s, new_s
        old_t, t = t, new_t
        step_num += 1

    x = old_s * sign_a
    y = old_t * sign_b
    g = old_r
    assert a * x + b * y == g

    back_sub: list[str] = []
    non_zero_divs = [d for d in division_history if d[3] != 0]
    for dividend, divisor, q, rem in reversed(non_zero_divs):
        back_sub.append(f"{rem} = {dividend} - {q} × {divisor}")

    bezout_eq = f"{a} × ({x}) + {b} × ({y}) = {g}"
    return {
        "a": a,
        "b": b,
        "gcd": g,
        "x": x,
        "y": y,
        "steps": steps,
        "back_substitution": back_sub,
        "bezout_equation": bezout_eq,
        "explanation": (
            f"The Extended Euclidean Algorithm yields gcd({a}, {b}) = {g} "
            f"and Bézout coefficients x = {x}, y = {y}, satisfying {bezout_eq}."
        ),
    }


def modular_inverse(a: int, m: int) -> dict[str, Any]:
    """Find x in [0, m - 1] such that a*x ≡ 1 (mod m) using Extended Euclidean Algorithm."""
    a = _ensure_int(a, "a")
    validate_modulus(m, min_value=2, name="Modulus m")

    a_norm = a % m
    ext = extended_gcd(a_norm, m)
    g = ext["gcd"]

    if g != 1:
        return {
            "exists": False,
            "a": a,
            "a_norm": a_norm,
            "m": m,
            "gcd": g,
            "inverse": None,
            "bezout_x": ext["x"],
            "bezout_y": ext["y"],
            "steps": ext["steps"],
            "back_substitution": ext["back_substitution"],
            "bezout_equation": ext["bezout_equation"],
            "verification": None,
            "explanation": (
                f"No modular inverse exists for {a} modulo {m} because "
                f"gcd({a_norm}, {m}) = {g} ≠ 1. A modular inverse exists if and only if "
                f"a and m are coprime (gcd(a, m) = 1)."
            ),
        }

    inv = ext["x"] % m
    assert (a * inv) % m == 1
    verification = f"{a} × {inv} = {a * inv} ≡ {(a * inv) % m} (mod {m})"

    return {
        "exists": True,
        "a": a,
        "a_norm": a_norm,
        "m": m,
        "gcd": 1,
        "inverse": inv,
        "bezout_x": ext["x"],
        "bezout_y": ext["y"],
        "steps": ext["steps"],
        "back_substitution": ext["back_substitution"],
        "bezout_equation": ext["bezout_equation"],
        "verification": verification,
        "explanation": (
            f"Since gcd({a_norm}, {m}) = 1, the inverse exists. From Bézout's identity "
            f"{a_norm}({ext['x']}) + {m}({ext['y']}) = 1, reducing modulo {m} gives "
            f"x = {ext['x']} mod {m} = {inv}."
        ),
    }


def solve_linear_congruence(a: int, b: int, m: int) -> dict[str, Any]:
    """Solve the linear congruence a*x ≡ b (mod m)."""
    a = _ensure_int(a, "a")
    b = _ensure_int(b, "b")
    validate_modulus(m, min_value=2, name="Modulus m")

    a_norm = a % m
    b_norm = b % m
    g = math.gcd(abs(a), m)
    gcd_info = euclidean_gcd(abs(a), m)

    # Case 1: gcd(a, m) does not divide b -> No solution
    if b % g != 0:
        return {
            "a": a,
            "b": b,
            "m": m,
            "gcd": g,
            "has_solution": False,
            "num_solutions": 0,
            "solutions": [],
            "general_form": "No solution",
            "reduced_congruence": None,
            "inverse_info": None,
            "gcd_steps": gcd_info["steps"],
            "verifications": [],
            "explanation": (
                f"No solution exists because gcd({a}, {m}) = {g} does not divide b = {b} "
                f"({b} mod {g} = {b % g} ≠ 0)."
            ),
        }

    # Case 2: a ≡ 0 (mod m) and b ≡ 0 (mod m) -> All m residues satisfy the congruence
    if a_norm == 0 and b_norm == 0:
        solutions = list(range(m))
        preview = solutions if m <= 20 else solutions[:20]
        verifications = [f"{a}({x}) - {b} = {a * x - b} ≡ 0 (mod {m})" for x in preview]
        return {
            "a": a,
            "b": b,
            "m": m,
            "gcd": g,
            "has_solution": True,
            "num_solutions": m,
            "solutions": solutions,
            "general_form": f"x ≡ any integer (mod {m})",
            "reduced_congruence": "0·x ≡ 0 (mod 1)",
            "inverse_info": None,
            "gcd_steps": gcd_info["steps"],
            "verifications": verifications,
            "explanation": (
                f"Since a ≡ 0 (mod {m}) and b ≡ 0 (mod {m}), gcd({a}, {m}) = {m} divides {b}. "
                f"Every residue class 0, 1, ..., {m - 1} is a solution ({m} incongruent solutions)."
            ),
        }

    # Case 3 & 4: g divides b and m // g >= 2
    a_red = a // g
    b_red = b // g
    m_red = m // g

    inv_info = modular_inverse(a_red, m_red)
    a_red_inv = inv_info["inverse"]
    x0 = (a_red_inv * (b_red % m_red)) % m_red
    solutions = sorted({(x0 + k * m_red) % m for k in range(g)})

    for sol in solutions:
        assert (a * sol - b) % m == 0

    verifications = [
        f"{a} × {sol} = {a * sol} ≡ {(a * sol) % m} (mod {m})  ✓"
        for sol in (solutions if len(solutions) <= 20 else solutions[:20])
    ]

    if g == 1:
        general_form = f"x ≡ {solutions[0]} (mod {m})"
        reduced_str = None
        explanation = (
            f"Since gcd({a}, {m}) = 1, there is a unique solution modulo {m}. "
            f"The modular inverse of {a} mod {m} is {a_red_inv}. "
            f"Multiplying both sides by {a_red_inv}: "
            f"x ≡ {a_red_inv} × {b} = {a_red_inv * b} ≡ {solutions[0]} (mod {m})."
        )
    else:
        general_form = f"x ≡ {x0} (mod {m_red})  →  {g} solutions mod {m}"
        reduced_str = f"{a_red}x ≡ {b_red} (mod {m_red})"
        explanation = (
            f"Since gcd({a}, {m}) = {g} divides b = {b}, there are exactly {g} "
            f"incongruent solutions modulo {m}. Dividing the entire congruence by {g} gives "
            f"{reduced_str}. Solving gives x₀ ≡ {x0} (mod {m_red}), and adding multiples of "
            f"{m_red} produces all {g} solutions: {solutions}."
        )

    return {
        "a": a,
        "b": b,
        "m": m,
        "gcd": g,
        "has_solution": True,
        "num_solutions": len(solutions),
        "solutions": solutions,
        "general_form": general_form,
        "reduced_congruence": reduced_str,
        "inverse_info": inv_info,
        "gcd_steps": gcd_info["steps"],
        "verifications": verifications,
        "explanation": explanation,
    }


def _prime_factorization(n: int) -> list[tuple[int, int]]:
    factors: list[tuple[int, int]] = []
    temp = n
    divisor = 2
    while divisor * divisor <= temp:
        if temp % divisor == 0:
            count = 0
            while temp % divisor == 0:
                temp //= divisor
                count += 1
            factors.append((divisor, count))
        divisor = 3 if divisor == 2 else divisor + 2
    if temp > 1:
        factors.append((temp, 1))
    return factors


def euler_totient(n: int) -> dict[str, Any]:
    """Compute Euler's totient function phi(n) for 1 <= n <= 10,000,000."""
    n = _ensure_int(n, "n")
    if n < 1 or n > 10_000_000:
        raise ValueError(
            f"Please enter an integer n between 1 and 10,000,000 (got {n})."
        )

    if n == 1:
        return {
            "n": 1,
            "phi": 1,
            "factors": [],
            "factorization_str": "1",
            "formula_steps": "φ(1) = 1 (by definition, gcd(1, 1) = 1)",
            "classification": "unit",
            "coprimes": [1],
            "rsa_note": "n = 1 is not used in RSA; RSA requires n = p × q for distinct primes p, q.",
        }

    factors = _prime_factorization(n)
    factor_str = " × ".join(f"{p}^{exp}" if exp > 1 else f"{p}" for p, exp in factors)

    phi_val = n
    product_terms: list[str] = []
    for p, exp in factors:
        phi_val = (phi_val // p) * (p - 1)
        if exp == 1:
            product_terms.append(f"({p} - 1)")
        else:
            product_terms.append(f"({p}^{exp} - {p}^{exp - 1})")

    formula_steps = f"φ({n}) = " + " × ".join(product_terms) + f" = {phi_val}"

    if len(factors) == 1 and factors[0][1] == 1:
        classification = "prime"
        rsa_note = (
            f"{n} is prime, so every integer from 1 to {n - 1} is coprime to {n}: "
            f"φ({n}) = {n} - 1 = {phi_val}. In RSA, primes p and q satisfy φ(p) = p - 1."
        )
    elif len(factors) == 2 and factors[0][1] == 1 and factors[1][1] == 1:
        p, q = factors[0][0], factors[1][0]
        classification = "rsa_semiprime"
        rsa_note = (
            f"{n} = {p} × {q} is a product of two distinct primes — exactly the form of an RSA modulus! "
            f"By multiplicativity of φ, φ(n) = (p - 1)(q - 1) = ({p - 1})({q - 1}) = {phi_val}. "
            f"RSA picks e coprime to φ(n) and computes d ≡ e⁻¹ (mod φ(n))."
        )
    else:
        classification = "composite"
        rsa_note = (
            f"Because {n} = {factor_str} is composite, φ({n}) counts integers in 1..{n} "
            f"coprime to {n}. For RSA, n must specifically be a product of two distinct primes p × q."
        )

    coprimes = [k for k in range(1, n + 1) if math.gcd(k, n) == 1] if n <= 50 else None

    return {
        "n": n,
        "phi": phi_val,
        "factors": factors,
        "factorization_str": factor_str,
        "formula_steps": formula_steps,
        "classification": classification,
        "coprimes": coprimes,
        "rsa_note": rsa_note,
    }
