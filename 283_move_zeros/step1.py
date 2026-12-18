class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zero_index = 0

        for index in range(len(nums)):
            if nums[index] != 0:
                nums[zero_index] = nums[index]
                zero_index += 1

        for index in range(zero_index, len(nums)):
            nums[index] = 0
