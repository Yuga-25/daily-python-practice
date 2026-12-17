class Solution:
    def reverse(self, x: int) -> int:
        INT_MIN, INT_MAX = -2**31, 2**31 - 1
        sign = -1 if x < 0 else 1
        n = abs(x)
        rev = 0

        while n != 0:
            pop = n % 10
            n //= 10

            # Check overflow before updating rev to (rev * 10 + pop)
            if sign == 1:
                if rev > INT_MAX // 10 or (rev == INT_MAX // 10 and pop > INT_MAX % 10):
                    return 0
            else:
                # INT_MIN magnitude is 2**31 (2147483648)
                limit = abs(INT_MIN)
                if rev > limit // 10 or (rev == limit // 10 and pop > limit % 10):
                    return 0

            rev = rev * 10 + pop

        return sign * rev
