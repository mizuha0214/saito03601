class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        left = max(weights)
        right = sum(weights)

        while left < right:
            middle = (left + right) // 2
            days_needed = 1
            current_weight = 0
            for weight in weights:
                if current_weight + weight <= middle:
                    current_weight += weight
                else:
                    days_needed += 1
                    current_weight = weight
            if days_needed <= days:
                right = middle
            else:
                left = middle + 1

        return left




