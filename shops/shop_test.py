import pytest
from shops import apply_discount


@pytest.mark.parametrize(
    "price, percent, expected",
    [
        (100, 20, 80),
        (200, 50, 100),
        (50, 0, 50),
        (100, 100, 0),
    ],
)
def test_discount(price, percent, expected):
    assert apply_discount(price, percent) == expected