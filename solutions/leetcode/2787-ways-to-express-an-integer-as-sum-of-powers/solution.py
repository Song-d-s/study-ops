class Solution:
    def numberOfWays(self, n, x):
        dp = [1]+[0]*n
        for i in range(1,n+1):
            v = i**x
            if v>n:
                break
            for j in range(n,v-1,-1):
                dp[j] = (dp[j]+dp[j-v])%1000000007
        return dp[n]
