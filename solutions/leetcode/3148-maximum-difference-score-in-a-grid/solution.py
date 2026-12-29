class Solution:
    def maxScore(self, grid):
        best = float('-inf')
        low = [float('inf')]*len(grid[0])
        for row in grid:
            left = float('inf')
            for j,x in enumerate(row):
                prev = min(low[j],left)
                best = max(best,x-prev)
                low[j] = left = min(x,prev)
        return best
