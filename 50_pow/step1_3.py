class Solution:
    def myPow(self, x: float, n: int) -> float:
        exponent = abs(n)
        base = x

        result = 1.0
        while exponent > 0:
            if exponent % 2 == 1:
                result *= base

            base *= base
            exponent //= 2

        if n < 0:
            result = 1 / result

        return result