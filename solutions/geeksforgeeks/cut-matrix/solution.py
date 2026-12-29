class Solution:
    def findWays(self, mat, k):
        n,m = len(mat),len(mat[0])
        mod = 1000000007
        def blank(): return [[0]*(m+1) for _ in range(n+1)]
        down,right,dp = blank(),blank(),blank()
        for i in range(n-1,-1,-1):
            for j in range(m-1,-1,-1):
                down[i][j] = i+1 if mat[i][j] else min(down[i][j+1] or n+1,down[i+1][j] or n+1)%(n+1)
                right[i][j] = j+1 if mat[i][j] else min(right[i+1][j] or m+1,right[i][j+1] or m+1)%(m+1)
                dp[i][j] = int(bool(down[i][j]))
        for _ in range(k-1):
            a,b = blank(),blank()
            for i in range(n-1,-1,-1):
                for j in range(m-1,-1,-1):
                    a[i][j] = dp[i][j]+a[i+1][j]
                    b[i][j] = dp[i][j]+b[i][j+1]
                    if down[i][j]:
                        dp[i][j] = (a[down[i][j]][j]+b[i][right[i][j]])%mod
        return dp[0][0]
