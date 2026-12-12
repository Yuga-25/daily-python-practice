# LeetCode 9: Palindrome Number
# Idea: Convert the number to text (str(x)) and compare it with its reversed slice ([::-1])
class Solution:
    def isPalindrome(self, x: int) -> bool:
        s = str(x)
        return s == s[::-1]
