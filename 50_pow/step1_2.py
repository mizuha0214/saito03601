class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n >= 0:
            exponent = n
            base = x
        else:
            exponent = -n
            base = 1 / x

        result = 1.0
        while exponent > 0:
            if exponent % 2 == 1:
                result *= base

            base *= base
            exponent = exponent // 2

        return  result
