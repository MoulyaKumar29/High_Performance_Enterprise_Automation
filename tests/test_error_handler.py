import pytest

from src.monitoring.error_handler import safe_divide


def test_successful_division():

    result = safe_divide(10, 2)

    assert result == 5.0


def test_division_by_zero():

    result = safe_divide(10, 0)

    assert result is None


def test_invalid_input():

    result = safe_divide(10, "hello")

    assert result is None


def test_negative_division():

    result = safe_divide(-10, 2)

    assert result == -5.0