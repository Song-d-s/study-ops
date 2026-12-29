class Solution:
    def countPaths(self, grid):
        m,n = len(grid),len(grid[0])
        dp = [[1]*n for _ in grid]
        cells = sorted((v,i,j) for i,row in enumerate(grid) for j,v in enumerate(row))
        for v,i,j in cells:
            for x,y in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)):
                if 0<=x<m and 0<=y<n and grid[x][y]<v:
                    dp[i][j] += dp[x][y]
            dp[i][j] %= 1000000007
        return sum(map(sum,dp))%1000000007
