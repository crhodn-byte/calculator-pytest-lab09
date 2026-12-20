from math import isqrt


class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def divide(a, b):
        if b == 0:
            raise ZeroDivisionError("division by zero")
        return a / b

    @staticmethod
    def is_prime_number(n):
        if not isinstance(n, int) or n < 2:
            return False
        return all(n % k for k in range(2, isqrt(n) + 1))
