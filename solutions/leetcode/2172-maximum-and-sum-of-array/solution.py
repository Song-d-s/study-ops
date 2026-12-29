class Solution:
    def maximumANDSum(self, nums, numSlots):
        from functools import cache
        @cache
        def dp(i,mask):
            if i==len(nums):
                return 0
            best = 0
            p = 1
            for j in range(1,numSlots+1):
                if mask//p%3<2:
                    best = max(best,(nums[i]&j)+dp(i+1,mask+p))
                p *= 3
            return best
        return dp(0,0)
