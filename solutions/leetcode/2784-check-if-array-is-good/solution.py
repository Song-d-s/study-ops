class Solution:
    def isGood(self, nums):
        n = len(nums) - 1
        return sorted(nums) == list(range(1,n+1)) + [n]
