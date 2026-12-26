"""Unit tests for the Fast Modular Exponentiation module."""

import pytest

from modules.fast_modular import fast_modular_exponentiation


def test_fast_mod_exp_textbook_example():
    res = fast_modular_exponentiation(7, 121, 13)
    assert res["result"] == 7
    assert res["expected"] == 7
    assert res["binary_exponent"] == "1111001"
    assert res["powers_of_two"] == [64, 32, 16, 8, 1]
    assert sum(res["powers_of_two"]) == 121

    # Verify every squaring step matches exact math
    for row in res["squaring_table"]:
        expected_sq = pow(7, row["power_of_two"], 13)
        assert row["square_mod"] == expected_sq


def test_fast_mod_exp_rsa_values():
    enc = fast_modular_exponentiation(2015, 17, 3233)
    assert enc["result"] == 2545

    dec = fast_modular_exponentiation(3185, 2753, 3233)
    assert dec["result"] == 1816


def test_fast_mod_exp_edge_cases():
    assert fast_modular_exponentiation(5, 0, 13)["result"] == 1
    assert fast_modular_exponentiation(5, 0, 1)["result"] == 0
    assert fast_modular_exponentiation(17, 25, 1)["result"] == 0
    assert fast_modular_exponentiation(-3, 5, 11)["result"] == pow(-3, 5, 11)


def test_fast_mod_exp_invalid_inputs():
    with pytest.raises(ValueError):
        fast_modular_exponentiation(7, -1, 13)
    with pytest.raises(ValueError):
        fast_modular_exponentiation(7, 10, 0)
