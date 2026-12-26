"""Affine Cipher module with modular inverse validation and collision preview."""

from __future__ import annotations

from typing import Any

from modules.modular_arithmetic import modular_inverse
from utils.formatting import letter_to_num, num_to_letter
from utils.validation import VALID_AFFINE_A_VALUES, validate_affine_key

VALID_A_VALUES: list[int] = list(VALID_AFFINE_A_VALUES)


def _affine_transform(text: str, a: int, b: int, mode: str) -> dict[str, Any]:
    validate_affine_key(a, b)
    inv_info = modular_inverse(a, 26)
    a_inv = inv_info["inverse"]

    output_chars: list[str] = []
    steps: list[dict[str, Any]] = []

    for idx, ch in enumerate(text):
        if ch.isascii() and ch.isalpha():
            is_lower = ch.islower()
            orig_num = letter_to_num(ch)
            if mode == "encrypt":
                raw = a * orig_num + b
                res_num = raw % 26
                op = f"({a}×{orig_num} + {b}) mod 26 = {raw} mod 26 = {res_num}"
            else:
                diff = orig_num - b
                raw = a_inv * diff
                res_num = raw % 26
                op = f"{a_inv}×({orig_num} - {b}) mod 26 = {raw} mod 26 = {res_num}"
            res_char = num_to_letter(res_num, is_lower=is_lower)
            output_chars.append(res_char)
            steps.append(
                {
                    "index": idx,
                    "original_char": ch,
                    "is_alpha": True,
                    "original_num": orig_num,
                    "operation": op,
                    "result_num": res_num,
                    "result_char": res_char,
                }
            )
        else:
            output_chars.append(ch)
            steps.append(
                {
                    "index": idx,
                    "original_char": ch,
                    "is_alpha": False,
                    "original_num": None,
                    "operation": "Preserved (non-letter)",
                    "result_num": None,
                    "result_char": ch,
                }
            )

    mapping_table = []
    for p in range(26):
        c = (a * p + b) % 26
        mapping_table.append(
            {
                "plain_num": p,
                "plain_letter": num_to_letter(p),
                "cipher_num": c,
                "cipher_letter": num_to_letter(c),
            }
        )

    formula = (
        f"C = ({a}P + {b}) mod 26"
        if mode == "encrypt"
        else f"P = {a_inv}(C - {b}) mod 26   [since {a}⁻¹ ≡ {a_inv} (mod 26)]"
    )

    return {
        "mode": mode,
        "input_text": text,
        "output_text": "".join(output_chars),
        "a": a,
        "b": b,
        "a_inv": a_inv,
        "inverse_info": inv_info,
        "formula": formula,
        "steps": steps,
        "mapping_table": mapping_table,
    }


def affine_encrypt(plaintext: str, a: int, b: int) -> dict[str, Any]:
    """Encrypt plaintext using the Affine Cipher C = (aP + b) mod 26."""
    return _affine_transform(plaintext, a, b, mode="encrypt")


def affine_decrypt(ciphertext: str, a: int, b: int) -> dict[str, Any]:
    """Decrypt ciphertext using the Affine Cipher P = a^(-1)(C - b) mod 26."""
    return _affine_transform(ciphertext, a, b, mode="decrypt")


def affine_collision_preview(a: int, b: int) -> list[dict[str, Any]]:
    """Show how each plaintext letter maps under (aP + b) mod 26, highlighting collisions.

    Intended for educational error visualization when gcd(a, 26) != 1.
    """
    counts: dict[int, list[str]] = {}
    rows: list[dict[str, Any]] = []
    for p in range(26):
        c = (a * p + b) % 26
        p_ch = num_to_letter(p)
        counts.setdefault(c, []).append(p_ch)
        rows.append(
            {
                "plain_num": p,
                "plain_letter": p_ch,
                "cipher_num": c,
                "cipher_letter": num_to_letter(c),
            }
        )

    for row in rows:
        collisions = counts[row["cipher_num"]]
        row["collision_count"] = len(collisions)
        row["collides_with"] = ", ".join(collisions)
    return rows
