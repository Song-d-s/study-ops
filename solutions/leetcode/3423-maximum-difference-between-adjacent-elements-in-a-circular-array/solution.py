class Solution:
    def maxAdjacentDistance(self, nums):
        return max(abs(x-nums[i-1]) for i,x in enumerate(nums))
