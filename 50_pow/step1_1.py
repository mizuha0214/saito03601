class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n >= 0:
            exponent = n
            base = x
        else:
            exponent = -n
            base = 1 / x

        result = 1.0
        for i in range(exponent):
            result *= base

        return result