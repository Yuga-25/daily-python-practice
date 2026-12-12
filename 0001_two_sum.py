# LeetCode 1: Two Sum
# Idea: Check pairs of indices (i, j) until nums[i] + nums[j] == target
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]
