class Solution:
    def countSubmatrices(self, grid, k):
        cols = [0]*len(grid[0])
        ans = 0
        for row in grid:
            total = 0
            for i,x in enumerate(row):
                cols[i] += x
                total += cols[i]
                ans += total<=k
        return ans
