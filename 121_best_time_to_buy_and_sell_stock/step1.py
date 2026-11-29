class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit = 0
        min_price = prices[0]

        for price in prices:
            min_price = min(
                min_price,
                price
            )
            profit = price - min_price

            max_profit = max(
                max_profit,
                profit
            )

        return max_profit
