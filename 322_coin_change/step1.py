class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        min_coins = [float('inf')] * (amount + 1)
        min_coins[0] = 0

        for i in range(1, amount + 1):
            for coin in coins:
                if i - coin >= 0:
                    min_coins[i] = min(
                        min_coins[i],
                        min_coins[i- coin] + 1
                    )

        if min_coins[amount] == float('inf'):
            return -1

        return min_coins[amount]
