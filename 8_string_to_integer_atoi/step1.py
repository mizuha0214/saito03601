class Solution:
    def myAtoi(self, s: str) -> int:
        index = 0
        while index < len(s) and s[index] == " ":
            index += 1

        sign = 1
        if index < len(s) and s[index] == "-":
            sign = -1
            index += 1
        elif index < len(s) and s[index] == "+":
            index += 1

        result = 0
        while index < len(s) and s[index].isdigit():
            result = result * 10 + (ord(s[index]) - ord("0"))
            index += 1

        result = result * sign

        if result > 2147483647:
            return 2147483647
        if result < -2147483648:
            return -2147483648

        return result


