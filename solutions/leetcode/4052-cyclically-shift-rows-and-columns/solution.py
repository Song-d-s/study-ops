class Solution:
    def cyclicShift(self, n: int, grid: list[list[int]], rowShift: list[int], colShift: list[int]) -> list[list[int]]:
        out = [[0] * n for _ in range(n)]
        for r in range(n):
            for c in range(n):
                # Undo the column shift before undoing the row shift.
                src_r = (r + colShift[c]) % n
                src_c = (c + rowShift[src_r]) % n
                out[r][c] = grid[src_r][src_c]
        return out
