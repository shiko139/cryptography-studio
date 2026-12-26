"""Fast Modular Exponentiation using binary repeated squaring."""

from __future__ import annotations

from typing import Any

from utils.validation import validate_modulus


def fast_modular_exponentiation(base: int, exponent: int, modulus: int) -> dict[str, Any]:
    """Compute base^exponent mod modulus step by step using repeated squaring."""
    if isinstance(base, bool) or not isinstance(base, int):
        raise ValueError("Base 'a' must be an integer.")
    if isinstance(exponent, bool) or not isinstance(exponent, int):
        raise ValueError("Exponent 'b' must be an integer.")
    validate_modulus(modulus, min_value=1, name="Modulus m")
    if exponent < 0:
        raise ValueError(
            "Exponent 'b' must be a non-negative integer (b ≥ 0) for fast modular exponentiation."
        )

    expected = pow(base, exponent, modulus)
    reduced_base = base % modulus

    if modulus == 1:
        return {
            "base": base,
            "reduced_base": 0,
            "exponent": exponent,
            "modulus": modulus,
            "binary_exponent": format(exponent, "b"),
            "powers_of_two": [],
            "decomposition_str": f"{exponent}",
            "squaring_table": [],
            "selected_powers": [],
            "multiplication_steps": [],
            "result": 0,
            "expected": expected,
            "explanation": "Every integer modulo 1 is congruent to 0, so the result is 0.",
        }

    if exponent == 0:
        return {
            "base": base,
            "reduced_base": reduced_base,
            "exponent": 0,
            "modulus": modulus,
            "binary_exponent": "0",
            "powers_of_two": [],
            "decomposition_str": "0",
            "squaring_table": [],
            "selected_powers": [],
            "multiplication_steps": [],
            "result": expected,
            "expected": expected,
            "explanation": f"By definition, any integer raised to the power 0 is 1, and 1 mod {modulus} = {expected}.",
        }

    binary_exp = format(exponent, "b")
    bit_len = len(binary_exp)

    squaring_table: list[dict[str, Any]] = []
    selected_powers: list[dict[str, Any]] = []
    powers_of_two_desc: list[int] = []
    multiplication_steps: list[dict[str, Any]] = []

    current_power = reduced_base
    running_result = 1

    for i in range(bit_len):
        power_of_two = 1 << i
        bit = (exponent >> i) & 1

        if i == 0:
            prev_val = None
            calc = f"{base} mod {modulus} = {reduced_base}"
        else:
            prev_val = current_power
            sq = prev_val * prev_val
            current_power = sq % modulus
            calc = f"({prev_val}²) mod {modulus} = {sq} mod {modulus} = {current_power}"

        running_before = running_result
        if bit == 1:
            powers_of_two_desc.append(power_of_two)
            prod = running_before * current_power
            running_result = prod % modulus
            mult_step = {
                "step": len(multiplication_steps) + 1,
                "power_of_two": power_of_two,
                "factor": current_power,
                "running_before": running_before,
                "calculation": f"({running_before} × {current_power}) mod {modulus} = {prod} mod {modulus} = {running_result}",
                "running_after": running_result,
            }
            multiplication_steps.append(mult_step)

        row = {
            "bit_index": i,
            "power_of_two": power_of_two,
            "bit": bit,
            "prev_value": prev_val,
            "calculation": calc,
            "square_mod": current_power,
            "selected": bit == 1,
            "running_before": running_before,
            "running_after": running_result,
        }
        squaring_table.append(row)
        if bit == 1:
            selected_powers.append(row)

    powers_of_two = list(reversed(powers_of_two_desc))
    decomposition_str = " + ".join(str(p) for p in powers_of_two)

    assert running_result == expected, (
        f"Internal mismatch: computed {running_result} != pow() {expected}"
    )

    selected_terms_str = " × ".join(
        f"{base}^{row['power_of_two']}" for row in selected_powers
    )
    selected_vals_str = " × ".join(str(row["square_mod"]) for row in selected_powers)
    explanation = (
        f"Write the exponent {exponent} in binary as ({binary_exp})₂ = {decomposition_str}. "
        f"Therefore {base}^{exponent} ≡ {selected_terms_str} ≡ {selected_vals_str} (mod {modulus}). "
        f"Multiplying the selected terms modulo {modulus} yields {running_result}."
    )

    return {
        "base": base,
        "reduced_base": reduced_base,
        "exponent": exponent,
        "modulus": modulus,
        "binary_exponent": binary_exp,
        "powers_of_two": powers_of_two,
        "decomposition_str": decomposition_str,
        "squaring_table": squaring_table,
        "selected_powers": selected_powers,
        "multiplication_steps": multiplication_steps,
        "result": running_result,
        "expected": expected,
        "explanation": explanation,
    }
