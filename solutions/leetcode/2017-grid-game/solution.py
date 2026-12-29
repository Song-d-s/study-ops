class Solution:
    def gridGame(self, grid):
        top = sum(grid[0])
        bottom = 0
        best = top
        for a,b in zip(*grid):
            top -= a
            best = min(best,max(top,bottom))
            bottom += b
        return best
