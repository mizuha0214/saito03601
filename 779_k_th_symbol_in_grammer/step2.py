class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        count = 0

        for i in range(n, 1, -1):
            row_length = 2 ** (i - 1)
            previous_row_length = row_length // 2

            if k > previous_row_length:
                k = k - previous_row_length
                count += 1

        return count % 2