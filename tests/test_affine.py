"""Unit tests for the Affine Cipher module."""

import pytest

from modules.affine import (
    VALID_A_VALUES,
    affine_collision_preview,
    affine_decrypt,
    affine_encrypt,
)


def test_affine_encrypt_decrypt_standard_example():
    # a = 5, b = 8 => 5^-1 mod 26 = 21
    enc = affine_encrypt("HELLO", 5, 8)
    assert enc["output_text"] == "RCLLA"
    assert enc["a_inv"] == 21
    assert enc["inverse_info"]["exists"] is True

    dec = affine_decrypt("RCLLA", 5, 8)
    assert dec["output_text"] == "HELLO"


def test_affine_roundtrip_all_valid_a_values():
    sample = "Discrete Math: Cryptography Studio!"
    for a in VALID_A_VALUES:
        enc = affine_encrypt(sample, a, 11)
        dec = affine_decrypt(enc["output_text"], a, 11)
        assert dec["output_text"] == sample
        assert (a * enc["a_inv"]) % 26 == 1


@pytest.mark.parametrize("bad_a", [0, 2, 4, 6, 8, 10, 12, 13, 14, 16, 18, 20, 22, 24, 26])
def test_affine_rejects_invalid_a_keys(bad_a: int):
    with pytest.raises(ValueError) as exc:
        affine_encrypt("HELLO", bad_a, 8)
    assert "no modular inverse" in str(exc.value).lower()
    assert "gcd(" in str(exc.value).lower()


def test_affine_collision_preview_shows_collisions_for_invalid_key():
    preview = affine_collision_preview(2, 5)
    assert len(preview) == 26
    assert all(row["collision_count"] == 2 for row in preview)

    valid_preview = affine_collision_preview(5, 8)
    assert all(row["collision_count"] == 1 for row in valid_preview)


def test_affine_negative_b_and_case_preservation():
    enc = affine_encrypt("AaZz!", 7, -3)
    dec = affine_decrypt(enc["output_text"], 7, -3)
    assert dec["output_text"] == "AaZz!"
