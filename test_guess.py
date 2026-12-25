"""Tests for guess.py. Run with:  pytest"""

import pytest

from guess import play_bot, play_linear_bot


@pytest.mark.parametrize("n", [1, 2, 3, 7, 8, 100, 128, 1000])
def test_bot_never_exceeds_theory_bound(n):
    bound = n.bit_length()  # equals floor(log2(n)) + 1
    for secret in range(1, n + 1):
        assert play_bot(secret, 1, n) <= bound


@pytest.mark.parametrize("n", [1, 10, 100])
def test_linear_bot_needs_secret_guesses(n):
    for secret in range(1, n + 1):
        assert play_linear_bot(secret, 1, n) == secret


def test_bot_rejects_secret_outside_range():
    with pytest.raises(ValueError):
        play_bot(101, 1, 100)
