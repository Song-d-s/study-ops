class Solution:
    def largestSumOfAverages(self,nums,k):
        from itertools import accumulate
        from functools import cache
        p=[0]+list(accumulate(nums))
        n=len(nums)
        @cache
        def f(i,r):
            if r==1: return (p[n]-p[i])/(n-i)
            return max((p[j]-p[i])/(j-i)+f(j,r-1) for j in range(i+1,n-r+2))
        return f(0,k)
