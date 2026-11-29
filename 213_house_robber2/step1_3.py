class Solution:
    def rob(self, nums: list[int]) -> int:
        def rob_line(houses: list[int]) -> int:
            previous_two = 0
            previous_one = 0

            for money in houses:
                current = max(
                    previous_one,
                    previous_two + money
                )
                previous_two = previous_one
                previous_one = current

            return previous_one

        if len(nums) == 1:
            return nums[0]

        return max(
            rob_line(nums[:-1]),
            rob_line(nums[1:])
        )