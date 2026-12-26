"""Educational RSA Cryptosystem module with block encoding and repeated-squaring steps."""

from __future__ import annotations

from typing import Any

from modules.fast_modular import fast_modular_exponentiation
from modules.modular_arithmetic import modular_inverse
from utils.formatting import (
    clean_letters,
    format_zero_padded,
    letter_to_num,
    num_to_letter,
    parse_int_blocks,
)
from utils.validation import validate_rsa_params


def determine_block_config(n: int) -> tuple[int, int, str]:
    """Determine (letters_per_block, block_digits, explanation) based on modulus n."""
    if n > 2525:
        letters_per_block = 2
        block_digits = 4
        explanation = (
            f"Because n = {n} > 2525 (the largest 2-letter block ZZ = 2525), "
            f"the standard textbook 2-letter (4-digit) block format is used (0000 to 2525)."
        )
    elif n > 25:
        letters_per_block = 1
        block_digits = 2
        explanation = (
            f"Because 25 < n = {n} ≤ 2525, 2-letter blocks like ZZ (2525) can exceed n. "
            f"Block size automatically adapts to 1 letter (2-digit blocks: 00 to 25)."
        )
    else:
        letters_per_block = 0
        block_digits = 0
        explanation = (
            f"Modulus n = {n} is too small for the A–Z alphabet (00–25 requires n > 25). "
            f"Please choose larger primes p and q (e.g., p=53, q=61 for standard 4-digit blocks)."
        )
    return letters_per_block, block_digits, explanation


def generate_rsa_keys(p: int, q: int, e: int) -> dict[str, Any]:
    """Generate educational RSA public and private keys with full step details."""
    n, phi_n = validate_rsa_params(p, q, e)
    d_info = modular_inverse(e, phi_n)
    d = d_info["inverse"]

    letters_per_block, plain_digits, block_explanation = determine_block_config(n)
    cipher_digits = max(len(str(n - 1)), plain_digits)

    return {
        "p": p,
        "q": q,
        "n": n,
        "phi_n": phi_n,
        "e": e,
        "d": d,
        "public_key": (n, e),
        "private_key": (n, d),
        "d_inverse_info": d_info,
        "letters_per_block": letters_per_block,
        "plain_block_digits": plain_digits,
        "cipher_digits": cipher_digits,
        "block_format_explanation": block_explanation,
        "verification": f"({e} × {d}) mod {phi_n} = {(e * d) % phi_n}",
    }


def text_to_blocks(
    plaintext: str,
    n: int,
    letters_per_block: int | None = None,
    pad_char: str = "X",
) -> dict[str, Any]:
    """Encode uppercase ASCII letters into numeric RSA blocks using A=00 .. Z=25."""
    auto_lpb, _, _ = determine_block_config(n)
    lpb = auto_lpb if letters_per_block is None else letters_per_block
    if lpb <= 0:
        raise ValueError(
            f"Modulus n = {n} is too small to encode A–Z letters (requires n > 25)."
        )

    cleaned, removed = clean_letters(plaintext)
    if not cleaned:
        raise ValueError("Please enter at least one English letter (A–Z) to encrypt.")

    padded = False
    padded_text = cleaned
    if len(padded_text) % lpb != 0:
        pad_needed = lpb - (len(padded_text) % lpb)
        padded_text += pad_char.upper() * pad_needed
        padded = True

    block_digits = lpb * 2
    blocks: list[dict[str, Any]] = []
    for i in range(0, len(padded_text), lpb):
        chunk = padded_text[i : i + lpb]
        block_str = "".join(f"{letter_to_num(ch):02d}" for ch in chunk)
        block_val = int(block_str)
        if block_val >= n:
            raise ValueError(
                f"Block '{chunk}' ({block_str}) = {block_val} is not less than n = {n}. "
                f"RSA requires M < n so that decryption recovers M uniquely. "
                f"Use larger primes or a smaller block size."
            )
        blocks.append(
            {
                "letters": chunk,
                "block_str": format_zero_padded(block_val, block_digits),
                "value": block_val,
            }
        )

    return {
        "original_text": plaintext,
        "cleaned_text": cleaned,
        "removed_chars": removed,
        "padded_text": padded_text,
        "padded": padded,
        "pad_char": pad_char.upper(),
        "letters_per_block": lpb,
        "block_digits": block_digits,
        "blocks": blocks,
    }


def blocks_to_text(blocks: list[int], letters_per_block: int) -> dict[str, Any]:
    """Decode numeric RSA blocks back into letters using 2 digits per letter (00..25)."""
    if letters_per_block <= 0:
        raise ValueError("letters_per_block must be positive.")

    block_digits = letters_per_block * 2
    decoded_blocks: list[dict[str, Any]] = []
    letters_out: list[str] = []

    for val in blocks:
        if val < 0:
            raise ValueError(f"Decrypted block value cannot be negative (got {val}).")
        padded_str = format_zero_padded(val, block_digits)
        if len(padded_str) > block_digits:
            raise ValueError(
                f"Decrypted block {val} exceeds {block_digits} digits for "
                f"{letters_per_block}-letter blocks. Verify that the matching RSA keys were used."
            )

        chunk_letters: list[str] = []
        for pos in range(0, block_digits, 2):
            code = int(padded_str[pos : pos + 2])
            if not (0 <= code <= 25):
                raise ValueError(
                    f"Decoded two-digit value {code:02d} inside block {padded_str} "
                    f"is outside A=00..Z=25. Check your RSA keys and ciphertext blocks."
                )
            chunk_letters.append(num_to_letter(code))

        chunk = "".join(chunk_letters)
        letters_out.append(chunk)
        decoded_blocks.append(
            {
                "value": val,
                "block_str": padded_str,
                "letters": chunk,
            }
        )

    return {
        "blocks": decoded_blocks,
        "text": "".join(letters_out),
    }


def rsa_encrypt_text(
    plaintext: str,
    n: int,
    e: int,
    letters_per_block: int | None = None,
) -> dict[str, Any]:
    """Encrypt plaintext with RSA using C = M^e mod n and record repeated-squaring steps."""
    encoded = text_to_blocks(plaintext, n, letters_per_block=letters_per_block)
    lpb = encoded["letters_per_block"]
    cipher_digits = max(len(str(n - 1)), lpb * 2)

    block_results: list[dict[str, Any]] = []
    cipher_int_blocks: list[int] = []
    cipher_str_blocks: list[str] = []

    for idx, blk in enumerate(encoded["blocks"], start=1):
        m_val = blk["value"]
        c_val = pow(m_val, e, n)
        fme = fast_modular_exponentiation(m_val, e, n)
        assert c_val == fme["result"]
        c_str = format_zero_padded(c_val, cipher_digits)
        cipher_int_blocks.append(c_val)
        cipher_str_blocks.append(c_str)
        block_results.append(
            {
                "block_index": idx,
                "letters": blk["letters"],
                "m_str": blk["block_str"],
                "m_value": m_val,
                "c_value": c_val,
                "c_str": c_str,
                "formula": f"{blk['block_str']}^{e} mod {n} = {c_str}",
                "fme_steps": fme,
            }
        )

    return {
        "plaintext": plaintext,
        "cleaned_text": encoded["cleaned_text"],
        "removed_chars": encoded["removed_chars"],
        "padded_text": encoded["padded_text"],
        "padded": encoded["padded"],
        "n": n,
        "e": e,
        "letters_per_block": lpb,
        "plain_block_digits": lpb * 2,
        "cipher_digits": cipher_digits,
        "block_results": block_results,
        "ciphertext_blocks_int": cipher_int_blocks,
        "ciphertext_blocks_str": cipher_str_blocks,
        "ciphertext_output": " ".join(cipher_str_blocks),
    }


def rsa_decrypt_blocks(
    ciphertext_input: str | list[int],
    n: int,
    d: int,
    letters_per_block: int | None = None,
) -> dict[str, Any]:
    """Decrypt RSA ciphertext blocks using M = C^d mod n and record repeated-squaring steps."""
    auto_lpb, _, _ = determine_block_config(n)
    lpb = auto_lpb if letters_per_block is None else letters_per_block
    if lpb <= 0:
        raise ValueError(
            f"Modulus n = {n} is too small to decode A–Z letters (requires n > 25)."
        )

    plain_digits = lpb * 2
    cipher_digits = max(len(str(n - 1)), plain_digits)

    if isinstance(ciphertext_input, str):
        parsed = parse_int_blocks(ciphertext_input)
    else:
        if not ciphertext_input:
            raise ValueError("Please provide at least one ciphertext block.")
        parsed = [(format_zero_padded(int(v), cipher_digits), int(v)) for v in ciphertext_input]

    block_results: list[dict[str, Any]] = []
    m_int_blocks: list[int] = []
    c_int_blocks: list[int] = []

    for idx, (raw_tok, c_val) in enumerate(parsed, start=1):
        if not (0 <= c_val < n):
            raise ValueError(
                f"Ciphertext block {raw_tok} ({c_val}) must satisfy 0 ≤ C < n = {n}."
            )
        m_val = pow(c_val, d, n)
        fme = fast_modular_exponentiation(c_val, d, n)
        assert m_val == fme["result"]
        m_str = format_zero_padded(m_val, plain_digits)
        c_str = format_zero_padded(c_val, cipher_digits)
        c_int_blocks.append(c_val)
        m_int_blocks.append(m_val)

        # Decode letters for this block (with clean error message if invalid)
        decoded_single = blocks_to_text([m_val], letters_per_block=lpb)
        chunk_letters = decoded_single["text"]

        block_results.append(
            {
                "block_index": idx,
                "raw_block": raw_tok,
                "c_str": c_str,
                "c_value": c_val,
                "m_value": m_val,
                "m_str": m_str,
                "letters": chunk_letters,
                "formula": f"{c_str}^{d} mod {n} = {m_str}",
                "fme_steps": fme,
            }
        )

    plaintext = "".join(r["letters"] for r in block_results)
    return {
        "n": n,
        "d": d,
        "letters_per_block": lpb,
        "plain_block_digits": plain_digits,
        "cipher_digits": cipher_digits,
        "block_results": block_results,
        "ciphertext_blocks_int": c_int_blocks,
        "decrypted_blocks_int": m_int_blocks,
        "decrypted_blocks_str": [r["m_str"] for r in block_results],
        "plaintext_output": plaintext,
    }


def rsa_verify_roundtrip(
    decrypted_plaintext: str,
    original_blocks: list[int],
    n: int,
    e: int,
    letters_per_block: int,
) -> dict[str, Any]:
    """Re-encrypt decrypted plaintext and confirm it reproduces original ciphertext blocks."""
    reencrypted = rsa_encrypt_text(
        decrypted_plaintext, n, e, letters_per_block=letters_per_block
    )
    cipher_digits = max(len(str(n - 1)), letters_per_block * 2)
    orig_str = [format_zero_padded(v, cipher_digits) for v in original_blocks]
    re_str = reencrypted["ciphertext_blocks_str"]
    matches = reencrypted["ciphertext_blocks_int"] == list(original_blocks)

    return {
        "matches": matches,
        "original_blocks_str": orig_str,
        "reencrypted_blocks_str": re_str,
        "original_str": " ".join(orig_str),
        "reencrypted_str": " ".join(re_str),
        "explanation": (
            f"Round-trip verification PASSED: re-encrypting '{decrypted_plaintext}' "
            f"with public key (n={n}, e={e}) reproduces {' '.join(re_str)}."
            if matches
            else f"Round-trip verification FAILED: expected {' '.join(orig_str)}, "
            f"got {' '.join(re_str)}."
        ),
    }
