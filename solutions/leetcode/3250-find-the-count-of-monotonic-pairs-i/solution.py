class Solution:
    def countOfPairs(self, nums):
        from math import comb
        limit = nums[-1]-sum(max(0,y-x) for x,y in zip(nums,nums[1:]))
        if limit<0:
            return 0
        return comb(limit+len(nums),len(nums))%1000000007
