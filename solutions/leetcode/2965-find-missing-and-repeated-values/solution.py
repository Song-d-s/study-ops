class Solution:
    def findMissingAndRepeatedValues(self, grid):
        from collections import Counter
        counts = Counter(v for row in grid for v in row)
        return [next(i for i in range(1,len(grid)**2+1) if counts[i] == n) for n in (2,0)]
