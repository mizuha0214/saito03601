# n = 2, k = 2
class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        count = 0
        for i in range(n, 1, -1):
            row_length = 2**(i-1)
            if k > row_length // 2:
                k = k - 2 ** (i-2)
                count += 1

        if count % 2 == 1:
            return 1
        else:
            return 0