class Solution:
    def countWords(self, n, k):
        mod = 1000000007
        dp = [1]
        v = pow(5,k+1,mod)
        for i in range(1,n+1):
            bad = 0 if i<=k else v if i==k+1 else v*21*dp[i-k-2]
            dp.append((26*dp[-1]-bad)%mod)
        return dp[n]
