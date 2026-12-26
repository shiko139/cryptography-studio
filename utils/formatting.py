"""Formatting and text/block conversion helpers for Cryptography Studio."""

from __future__ import annotations

import re


def letter_to_num(ch: str) -> int:
    """Convert an ASCII letter A-Z or a-z to 0..25."""
    if len(ch) != 1 or not ch.isascii() or not ch.isalpha():
        raise ValueError(f"Expected a single ASCII letter A-Z, got {ch!r}.")
    return ord(ch.upper()) - ord("A")


def num_to_letter(num: int, is_lower: bool = False) -> str:
    """Convert an integer modulo 26 to an ASCII letter, preserving case."""
    val = num % 26
    base = ord("a") if is_lower else ord("A")
    return chr(base + val)


def format_zero_padded(value: int, width: int) -> str:
    """Format a non-negative integer as a zero-padded decimal string."""
    if value < 0:
        return f"-{abs(value):0{width}d}"
    return f"{value:0{width}d}"


def clean_letters(text: str) -> tuple[str, str]:
    """Return (uppercase ASCII letters only, removed non-letter characters)."""
    kept: list[str] = []
    removed: list[str] = []
    for ch in text:
        if ch.isascii() and ch.isalpha():
            kept.append(ch.upper())
        else:
            removed.append(ch)
    return "".join(kept), "".join(removed)


def parse_int_blocks(raw: str) -> list[tuple[str, int]]:
    """Parse whitespace- or comma-separated non-negative integer blocks."""
    tokens = [tok for tok in re.split(r"[\s,;]+", raw.strip()) if tok]
    if not tokens:
        raise ValueError("Please enter at least one numeric ciphertext block.")

    parsed: list[tuple[str, int]] = []
    for tok in tokens:
        if not tok.isdigit():
            raise ValueError(
                f"Invalid block {tok!r}: ciphertext blocks must be non-negative integers "
                f"separated by spaces or commas."
            )
        parsed.append((tok, int(tok)))
    return parsed
