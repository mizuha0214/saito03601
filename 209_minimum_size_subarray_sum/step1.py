class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        window_sum = 0
        min_length = len(nums) + 1
        left = 0

        for right in range(len(nums)):
            window_sum += nums[right]

            while window_sum >= target:
                min_length = min(min_length, right - left + 1)

                window_sum -= nums[left]
                left += 1

        if min_length == len(nums) + 1:
            return 0

        return min_length