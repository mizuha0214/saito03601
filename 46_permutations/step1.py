class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        # stackには 「ここまでに作った並び」と「まだ使っていない数字」
        stack = [([], nums)]
        result = []

        while stack:
            current, remaining = stack.pop()

            if not remaining:
                result.append(current)
                continue

            for num in remaining:
                next_current = current + [num]
                next_remaining = [value for value in remaining if value != num]

                stack.append((next_current, next_remaining))

        return result
