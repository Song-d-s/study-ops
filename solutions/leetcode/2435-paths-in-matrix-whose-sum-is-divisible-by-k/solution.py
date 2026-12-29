class Solution:
    def numberOfPaths(self, grid, k):
        dp = [[0]*k for _ in range(len(grid[0])+1)]
        dp[1][0] = 1
        for row in grid:
            for j,x in enumerate(row,1):
                cur = [(a+b)%1000000007 for a,b in zip(dp[j],dp[j-1])]
                r = x%k
                dp[j] = cur[-r:]+cur[:-r]
        return dp[-1][0]
