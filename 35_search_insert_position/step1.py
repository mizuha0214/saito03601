class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums)

        while left < right:
            middle = (left + right) // 2

            if target == nums[middle]:
                return middle
            elif target < nums[middle]:
                right = middle
            else:
                left = middle + 1

        return left


