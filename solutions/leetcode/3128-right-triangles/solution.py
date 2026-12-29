class Solution:
    def numberOfRightTriangles(self, grid):
        cols = list(map(sum,zip(*grid)))
        ans = 0
        for row in grid:
            n = sum(row)
            ans += sum((n-1)*(cols[i]-1) for i,v in enumerate(row) if v)
        return ans
