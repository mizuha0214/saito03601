class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        s_index = 0

        for t_index in range(len(t)):
            if s_index == len(s):
                return True

            if t[t_index] == s[s_index]:
                s_index += 1

        return s_index == len(s)