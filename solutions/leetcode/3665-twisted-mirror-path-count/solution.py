class Solution:
    def uniquePaths(self, grid):
        m,n = len(grid),len(grid[0])
        down = [0]*n
        down[0] = 1
        mod = 1000000007
        for row in grid:
            right = 0
            for j,mirror in enumerate(row):
                if mirror:
                    down[j],right = right,down[j]
                else:
                    down[j] = right = (down[j]+right)%mod
        return down[-1]
