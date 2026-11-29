class Solution:
    def rob(self, nums: list[int]) -> int:
        def rob_line(houses: list[int]) -> int:
            max_money = [0] * len(houses)

            max_money[0] = houses[0]
            max_money[1] = max(houses[0], houses[1])

            for i in range(2, len(houses)):
                max_money[i] = max(
                    max_money[i - 1],
                    max_money[i - 2] + houses[i]
                )

            return max_money[-1]

        if len(nums) == 1:
            return nums[0]

        if len(nums) == 2:
            return max(nums[0], nums[1])

        return max(
            rob_line(nums[:-1]),  # 1軒目を盗む → 最後は除外
            rob_line(nums[1:])    # 1軒目を盗まない → 最初は除外
        )