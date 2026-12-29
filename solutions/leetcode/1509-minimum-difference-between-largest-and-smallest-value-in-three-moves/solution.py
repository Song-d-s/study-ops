class Solution:
    def minDifference(self,nums):
        if len(nums)<=4: return 0
        nums.sort()
        return min(nums[i-4]-nums[i] for i in range(4))
