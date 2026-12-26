"""Unit tests for the RSA Cryptosystem module including all textbook examples."""

import pytest

from modules.rsa import (
    blocks_to_text,
    generate_rsa_keys,
    rsa_decrypt_blocks,
    rsa_encrypt_text,
    rsa_verify_roundtrip,
    text_to_blocks,
)


def test_rsa_example_1_encrypt_upload():
    keys = generate_rsa_keys(53, 61, 17)
    assert keys["n"] == 3233
    assert keys["phi_n"] == 3120
    assert keys["d"] == 2753
    assert keys["letters_per_block"] == 2

    enc = rsa_encrypt_text("UPLOAD", keys["n"], keys["e"])
    assert enc["ciphertext_output"] == "2545 2757 1211"
    assert enc["ciphertext_blocks_str"] == ["2545", "2757", "1211"]
    assert enc["block_results"][2]["m_str"] == "0003"  # AD leading zero preserved

    # Verify step-by-step fast mod exp matches pow()
    for blk in enc["block_results"]:
        assert blk["c_value"] == blk["fme_steps"]["result"]


def test_rsa_example_2_decrypt_squirrel():
    keys = generate_rsa_keys(53, 61, 17)
    assert keys["d"] == 2753

    dec = rsa_decrypt_blocks("3185 2038 2460 2550", keys["n"], keys["d"])
    assert dec["plaintext_output"] == "SQUIRREL"
    assert dec["decrypted_blocks_str"] == ["1816", "2008", "1717", "0411"]

    verify = rsa_verify_roundtrip(
        dec["plaintext_output"],
        dec["ciphertext_blocks_int"],
        keys["n"],
        keys["e"],
        dec["letters_per_block"],
    )
    assert verify["matches"] is True
    assert verify["reencrypted_str"] == "3185 2038 2460 2550"


def test_rsa_example_3_decrypt_silver_leading_zeros():
    keys = generate_rsa_keys(43, 59, 13)
    assert keys["n"] == 2537
    assert keys["phi_n"] == 2436
    assert keys["d"] == 937

    dec = rsa_decrypt_blocks("0667 1947 0671", keys["n"], keys["d"])
    assert dec["plaintext_output"] == "SILVER"
    assert dec["decrypted_blocks_str"] == ["1808", "1121", "0417"]

    verify = rsa_verify_roundtrip(
        dec["plaintext_output"],
        dec["ciphertext_blocks_int"],
        keys["n"],
        keys["e"],
        dec["letters_per_block"],
    )
    assert verify["matches"] is True
    assert verify["reencrypted_str"] == "0667 1947 0671"


def test_rsa_roundtrip_odd_length_padding():
    keys = generate_rsa_keys(53, 61, 17)
    enc = rsa_encrypt_text("CAT", keys["n"], keys["e"])
    assert enc["padded"] is True
    assert enc["padded_text"] == "CATX"
    dec = rsa_decrypt_blocks(enc["ciphertext_output"], keys["n"], keys["d"])
    assert dec["plaintext_output"] == "CATX"


def test_rsa_small_modulus_adapts_block_size():
    # p=7, q=11 -> n=77, phi=60, e=7 -> d=43
    keys = generate_rsa_keys(7, 11, 7)
    assert keys["n"] == 77
    assert keys["letters_per_block"] == 1

    enc = rsa_encrypt_text("HI", keys["n"], keys["e"])
    dec = rsa_decrypt_blocks(enc["ciphertext_output"], keys["n"], keys["d"])
    assert dec["plaintext_output"] == "HI"


def test_rsa_invalid_parameters():
    # Non-prime p
    with pytest.raises(ValueError):
        generate_rsa_keys(51, 61, 17)
    # Non-prime q
    with pytest.raises(ValueError):
        generate_rsa_keys(53, 60, 17)
    # p == q
    with pytest.raises(ValueError):
        generate_rsa_keys(53, 53, 17)
    # e <= 1
    with pytest.raises(ValueError):
        generate_rsa_keys(53, 61, 1)
    # e >= phi(n)
    with pytest.raises(ValueError):
        generate_rsa_keys(53, 61, 3120)
    # gcd(e, phi(n)) != 1
    with pytest.raises(ValueError):
        generate_rsa_keys(53, 61, 15)


def test_rsa_invalid_blocks():
    keys = generate_rsa_keys(53, 61, 17)
    # Block >= n
    with pytest.raises(ValueError):
        rsa_decrypt_blocks("3233", keys["n"], keys["d"])
    # Non-numeric block
    with pytest.raises(ValueError):
        rsa_decrypt_blocks("ABCD", keys["n"], keys["d"])
    # Empty ciphertext
    with pytest.raises(ValueError):
        rsa_decrypt_blocks("   ", keys["n"], keys["d"])
    # Too small modulus for A-Z blocks
    with pytest.raises(ValueError):
        text_to_blocks("A", n=21)
    # Invalid block decoding (code 27 > 25)
    with pytest.raises(ValueError):
        blocks_to_text([2700], letters_per_block=2)
