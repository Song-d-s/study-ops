class Solution:
    def constructProductMatrix(self, grid):
        m,n = len(grid),len(grid[0])
        ans = [[1]*n for _ in grid]
        p = 1
        for i in range(m):
            for j in range(n):
                ans[i][j] = p
                p = p*grid[i][j]%12345
        p = 1
        for i in reversed(range(m)):
            for j in reversed(range(n)):
                ans[i][j] = ans[i][j]*p%12345
                p = p*grid[i][j]%12345
        return ans
