class Solution:
    def maxSubarraySum(self, nums):
        prefix = low = base = 0
        ans = max(nums)
        removed = {}
        for x in nums:
            prefix += x
            ans = max(ans,prefix-low)
            if x<0:
                removed[x] = min(removed.get(x,0),base)+x
                low = min(low,removed[x])
            base = min(base,prefix)
            low = min(low,prefix)
        return ans
