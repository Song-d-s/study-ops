class Solution:
    def findMaximumLength(self, nums):
        from itertools import accumulate
        from bisect import bisect_left
        n = len(nums)
        p = list(accumulate(nums,initial=0))
        dp = [0]*(n+1)
        prev = [0]*(n+2)
        j = 0
        for i in range(1,n+1):
            j = max(j,prev[i])
            dp[i] = dp[j]+1
            nxt = bisect_left(p,2*p[i]-p[j])
            prev[nxt] = i
        return dp[n]
