class Solution:
    def maxSubsequence(self, nums, k):
        idx = sorted(range(len(nums)), key=nums.__getitem__, reverse=True)[:k]
        return [nums[i] for i in sorted(idx)]
