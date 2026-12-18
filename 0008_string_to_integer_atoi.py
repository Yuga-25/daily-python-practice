class Solution:
    def myAtoi(self, s: str) -> int:
        n = len(s)
        i = 0

        # 1. Ignore leading whitespace
        while i < n and s[i] == " ":
            i += 1

        # 2. Determine sign
        sign = 1
        if i < n and s[i] in ("+", "-"):
            if s[i] == "-":
                sign = -1
            i += 1

        # 3. Convert digits and clamp to signed 32-bit range [-2**31, 2**31 - 1]
        INT_MAX = 2**31 - 1
        INT_MIN = -(2**31)
        num = 0

        while i < n and "0" <= s[i] <= "9":
            digit = ord(s[i]) - ord("0")

            if sign == 1:
                if num > INT_MAX // 10 or (num == INT_MAX // 10 and digit > INT_MAX % 10):
                    return INT_MAX
            else:
                limit = -INT_MIN  # 2**31
                if num > limit // 10 or (num == limit // 10 and digit > limit % 10):
                    return INT_MIN

            num = num * 10 + digit
            i += 1

        return sign * num
