class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        # Two is the smallest prime gap. Taking every other index
        # attains the corresponding upper bound.
        return (len(nums) + 1) // 2
