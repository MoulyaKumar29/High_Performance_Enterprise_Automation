import pytest

from performance.profile_tasks import is_prime, count_primes


@pytest.mark.parametrize(
    "number, expected",
    [
        (2, True),
        (3, True),
        (7, True),
        (10, False),
        (15, False),
        (1, False),
        (0, False),
        (-5, False)
    ]
)
def test_is_prime(number, expected):

    assert is_prime(number) == expected


def test_count_primes():

    result = count_primes(100)

    assert result == 25