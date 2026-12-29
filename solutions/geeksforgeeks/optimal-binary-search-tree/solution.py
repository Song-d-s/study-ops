class Solution:
    def minCost(self, keys, freq):
        n = len(keys)
        dp = [[0]*(n+1) for _ in range(n+1)]
        for i in range(n-1,-1,-1):
            total = 0
            for j in range(i+1,n+1):
                total += freq[j-1]
                dp[i][j] = total+min(dp[i][k]+dp[k+1][j] for k in range(i,j))
        return dp[0][n]
