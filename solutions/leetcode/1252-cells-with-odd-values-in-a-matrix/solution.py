class Solution:
    def oddCells(self, m, n, indices):
        rows, cols = set(), set()
        for i, j in indices:
            rows ^= {i}
            cols ^= {j}
        a, b = len(rows), len(cols)
        return a * (n-b) + b * (m-a)
