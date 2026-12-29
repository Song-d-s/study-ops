class Solution:
    def equalPairs(self, grid):
        from collections import Counter
        rows = Counter(map(tuple,grid))
        return sum(rows[col] for col in zip(*grid))
