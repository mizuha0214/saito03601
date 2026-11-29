class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        if len(nums) == 2:
            return max(nums[0], nums[1])

        # 1件目を盗む
        max_money_steal_one = [0] * (len(nums) - 1)

        max_money_steal_one[0] = nums[0]
        max_money_steal_one[1] = max_money_steal_one[0]

        for i in range(2, len(nums)-1):
            max_money_steal_one[i] = max(
                max_money_steal_one[i-1],
                max_money_steal_one[i-2] + nums[i]
            )

        # 1件目を盗まない
        max_money_not_steal_one = [0] * len(nums)

        max_money_not_steal_one[0] = 0
        max_money_not_steal_one[1] = nums[1]

        for i in range(2, len(nums)):
            max_money_not_steal_one[i] = max(
                max_money_not_steal_one[i-1],
                max_money_not_steal_one[i-2] + nums[i]
            )

        return max(
            max_money_steal_one[len(nums)-2],
            max_money_not_steal_one[len(nums)-1]
        )

