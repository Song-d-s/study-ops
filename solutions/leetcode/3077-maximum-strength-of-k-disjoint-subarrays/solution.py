class Solution:
    def maximumStrength(self, nums, k):
        dp = [0]+[-10**25]*k
        end = [-10**25]*(k+1)
        for i,x in enumerate(nums):
            for j in range(min(i+1,k),0,-1):
                w = k-j+1
                end[j] = max(end[j],dp[j-1])+x*(w if j%2 else -w)
                dp[j] = max(dp[j],end[j])
        return dp[k]
