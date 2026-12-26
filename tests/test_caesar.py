"""Unit tests for the Caesar Cipher module."""

import pytest

from modules.caesar import caesar_decrypt, caesar_encrypt, caesar_transform


def test_caesar_hello_example():
    enc = caesar_encrypt("HELLO", 3)
    assert enc["output_text"] == "KHOOR"
    assert enc["formula"] == "C = (P + 3) mod 26"
    assert len(enc["steps"]) == 5

    dec = caesar_decrypt("KHOOR", 3)
    assert dec["output_text"] == "HELLO"
    assert dec["formula"] == "P = (C - 3) mod 26"


def test_caesar_preserves_case_and_punctuation():
    text = "Hello, Discrete Math 2026!"
    enc = caesar_encrypt(text, 5)
    assert enc["output_text"] == "Mjqqt, Inxhwjyj Rfym 2026!"
    dec = caesar_decrypt(enc["output_text"], 5)
    assert dec["output_text"] == text


def test_caesar_negative_and_large_shifts():
    enc_neg = caesar_encrypt("ABC", -3)
    assert enc_neg["output_text"] == "XYZ"
    assert caesar_decrypt("XYZ", -3)["output_text"] == "ABC"

    enc_large = caesar_encrypt("HELLO", 29)  # 29 mod 26 == 3
    assert enc_large["output_text"] == "KHOOR"
    assert enc_large["effective_shift"] == 3


def test_caesar_zero_shift_and_empty_text():
    assert caesar_encrypt("Fayoum", 0)["output_text"] == "Fayoum"
    assert caesar_encrypt("", 7)["output_text"] == ""
    assert len(caesar_encrypt("", 7)["alphabet_mapping"]) == 26


def test_caesar_invalid_shift_and_mode():
    with pytest.raises(ValueError):
        caesar_encrypt("HELLO", True)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        caesar_transform("HELLO", 3, mode="hash")
