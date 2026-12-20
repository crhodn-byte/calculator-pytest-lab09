import pytest
from calculator import Calculator as C


@pytest.mark.parametrize("a,b,total", [
    (2, 3, 5), (-4, 4, 0), (0, 0, 0), (0.1, 0.2, 0.3)
])
def test_add(a, b, total):
    assert C.add(a, b) == pytest.approx(total)


@pytest.mark.parametrize("a,b,result", [
    (10, 2, 5), (1, 4, 0.25), (-6, 3, -2), (0, 3, 0)
])
def test_divide(a, b, result):
    assert C.divide(a, b) == pytest.approx(result)


@pytest.mark.parametrize("a", [0, 8, -5])
def test_zero(a):
    with pytest.raises(ZeroDivisionError):
        C.divide(a, 0)


@pytest.mark.parametrize("n,prime", [
    (-3, False), (0, False), (1, False), (2, True),
    (3, True), (4, False), (49, False), (97, True)
])
def test_prime(n, prime):
    assert C.is_prime_number(n) is prime
