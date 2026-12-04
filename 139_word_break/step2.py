class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        word_set = set(wordDict)

        can_be_segmented = [False] * (len(s) + 1)
        can_be_segmented[0] = True

        for i in range(1, len(s) + 1):
            for j in range(i):
                if not can_be_segmented[j]:
                    continue

                if s[j:i] in word_set:
                    can_be_segmented[i] = True
                    break

        return can_be_segmented[len(s)]
