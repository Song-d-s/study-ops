class Solution:
    def countSubarrays(self, nums, minK, maxK):
        bad = lo = hi = -1
        ans = 0
        for i,x in enumerate(nums):
            if not minK<=x<=maxK:
                bad = i
            if x==minK:
                lo = i
            if x==maxK:
                hi = i
            ans += max(0,min(lo,hi)-bad)
        return ans
