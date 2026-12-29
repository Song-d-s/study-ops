class Solution:
    def maximizeSum(self, nums, k):
        return k*max(nums) + k*(k-1)//2
