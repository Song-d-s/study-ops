class Solution:
    def differenceOfDistinctValues(self, grid):
        m,n = len(grid),len(grid[0])
        ans = [[0]*n for _ in grid]
        for d in range(1-n,m):
            cells = [(i,i-d) for i in range(max(d,0),min(m,n+d))]
            seen = set()
            for i,j in cells:
                ans[i][j] = len(seen)
                seen.add(grid[i][j])
            seen.clear()
            for i,j in reversed(cells):
                ans[i][j] = abs(ans[i][j]-len(seen))
                seen.add(grid[i][j])
        return ans
