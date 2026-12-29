class Solution:
    def findWays(self, grid):
        n = len(grid)
        ways = [[0]*n for _ in grid]
        best = [[0]*n for _ in grid]
        ways[0][0] = 1
        best[0][0] = grid[0][0]
        for i,row in enumerate(grid):
            for j,v in enumerate(row):
                if not best[i][j]: continue
                for a,b,flag in ((i+1,j,2),(i,j+1,1)):
                    if a<n and b<n and v&flag:
                        ways[a][b] = (ways[a][b]+ways[i][j])%1000000007
                        best[a][b] = max(best[a][b],best[i][j]+grid[a][b])
        return [ways[-1][-1],best[-1][-1]]
