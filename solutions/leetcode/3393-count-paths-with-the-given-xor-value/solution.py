class Solution:
    def countPathsWithXorValue(self, grid, k):
        dp = [[0]*16 for _ in grid[0]]
        dp[0][0] = 1
        for row in grid:
            left = [0]*16
            for j,x in enumerate(row):
                left = dp[j] = [(left[v^x]+dp[j][v^x])%1000000007 for v in range(16)]
        return dp[-1][k]
