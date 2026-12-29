class Solution:
    def surfaceArea(self, grid):
        area = 0
        for i, row in enumerate(grid):
            for j, h in enumerate(row):
                if h:
                    area += 2 + 4*h
                    if i:
                        area -= 2 * min(h, grid[i-1][j])
                    if j:
                        area -= 2 * min(h, row[j-1])
        return area
