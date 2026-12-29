class Solution:
    def minimumCost(self, nums, cost, k):
        from itertools import accumulate
        a = list(accumulate(nums,initial=0))
        b = list(accumulate(cost,initial=0))
        n = len(nums)
        dp = [0]*(n+1)
        for i in range(1,n+1):
            dp[i] = min(dp[j]+a[i]*(b[i]-b[j])+k*(b[n]-b[j]) for j in range(i))
        return dp[n]
