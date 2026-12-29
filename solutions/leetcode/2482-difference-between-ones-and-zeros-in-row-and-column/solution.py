class Solution:
    def onesMinusZeros(self, grid):
        rows = [2*sum(row)-len(row) for row in grid]
        cols = [2*sum(col)-len(col) for col in zip(*grid)]
        return [[a+b for b in cols] for a in rows]
