class Solution:
    def getMaximumGold(self,grid):
        m,n=len(grid),len(grid[0])
        def dfs(i,j):
            if not (0<=i<m and 0<=j<n) or not grid[i][j]: return 0
            x=grid[i][j]
            grid[i][j]=0
            best=max(dfs(i-1,j),dfs(i+1,j),dfs(i,j+1),dfs(i,j-1))
            grid[i][j]=x
            return x+best
        return max(dfs(i,j) for i in range(m) for j in range(n))
