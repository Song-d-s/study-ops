class Solution:
    def maxSum(self, nums, k, m):
        from itertools import accumulate
        p = list(accumulate(nums,initial=0))
        n = len(nums)
        dp = [0]*(n+1)
        for count in range(1,k+1):
            nxt = [-10**15]*(n+1)
            best = -10**15
            for i in range(count*m,n+1):
                best = max(best,dp[i-m]-p[i-m])
                nxt[i] = max(nxt[i-1],best+p[i])
            dp = nxt
        return dp[n]
