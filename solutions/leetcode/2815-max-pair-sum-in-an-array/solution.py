class Solution:
    def maxSum(self, nums):
        seen = {}
        best = -1
        for x in nums:
            d = max(str(x))
            if d in seen:
                best = max(best,seen[d]+x)
            seen[d] = max(x,seen.get(d,0))
        return best
