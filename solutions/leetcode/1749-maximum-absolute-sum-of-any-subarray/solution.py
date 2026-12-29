class Solution:
    def maxAbsoluteSum(self,nums):
        lo=hi=s=0
        for x in nums:
            s+=x
            lo=min(lo,s)
            hi=max(hi,s)
        return hi-lo
