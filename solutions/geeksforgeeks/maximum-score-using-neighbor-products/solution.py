class Solution:
    def maxProductSum(self, arr):
        a = [1]+arr+[1]
        n = len(a)
        dp = [[0]*n for _ in a]
        for i in range(n-3,-1,-1):
            for j in range(i+2,n):
                dp[i][j] = max(dp[i][k]+dp[k][j]+a[i]*a[j]*a[k] for k in range(i+1,j))
        return dp[0][-1]
