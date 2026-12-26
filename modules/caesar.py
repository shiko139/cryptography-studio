"""Caesar Cipher module with step-by-step mathematical transformations."""

from __future__ import annotations

from typing import Any

from utils.formatting import letter_to_num, num_to_letter


def caesar_transform(text: str, shift: int, mode: str = "encrypt") -> dict[str, Any]:
    """Encrypt or decrypt text using the Caesar Cipher modulo 26."""
    if isinstance(shift, bool) or not isinstance(shift, int):
        raise ValueError("Shift key k must be an integer.")
    if mode not in ("encrypt", "decrypt"):
        raise ValueError("Mode must be 'encrypt' or 'decrypt'.")

    effective_shift = shift % 26
    output_chars: list[str] = []
    steps: list[dict[str, Any]] = []

    for idx, ch in enumerate(text):
        if ch.isascii() and ch.isalpha():
            is_lower = ch.islower()
            orig_num = letter_to_num(ch)
            if mode == "encrypt":
                res_num = (orig_num + shift) % 26
                op = f"({orig_num} + {shift}) mod 26 = {res_num}"
            else:
                res_num = (orig_num - shift) % 26
                op = f"({orig_num} - {shift}) mod 26 = {res_num}"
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

    alphabet_mapping = []
    for p in range(26):
        c = (p + shift) % 26 if mode == "encrypt" else (p - shift) % 26
        alphabet_mapping.append(
            {
                "plain_num": p,
                "plain_letter": num_to_letter(p),
                "cipher_num": c,
                "cipher_letter": num_to_letter(c),
            }
        )

    formula = (
        f"C = (P + {shift}) mod 26"
        if mode == "encrypt"
        else f"P = (C - {shift}) mod 26"
    )

    return {
        "mode": mode,
        "input_text": text,
        "output_text": "".join(output_chars),
        "shift": shift,
        "effective_shift": effective_shift,
        "formula": formula,
        "steps": steps,
        "alphabet_mapping": alphabet_mapping,
    }


def caesar_encrypt(plaintext: str, shift: int) -> dict[str, Any]:
    """Encrypt plaintext using the Caesar Cipher."""
    return caesar_transform(plaintext, shift, mode="encrypt")


def caesar_decrypt(ciphertext: str, shift: int) -> dict[str, Any]:
    """Decrypt ciphertext using the Caesar Cipher."""
    return caesar_transform(ciphertext, shift, mode="decrypt")
