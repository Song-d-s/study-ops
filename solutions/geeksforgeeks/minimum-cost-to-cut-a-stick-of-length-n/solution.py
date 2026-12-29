class Solution:
    def minCutCost(self, n, cuts):
        a = [0]+sorted(set(cuts))+[n]
        m = len(a)
        dp = [[0]*m for _ in a]
        for i in range(m-3,-1,-1):
            for j in range(i+2,m):
                dp[i][j] = a[j]-a[i]+min(dp[i][k]+dp[k][j] for k in range(i+1,j))
        return dp[0][-1]
