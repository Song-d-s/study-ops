class Solution:
    def maximumRows(self, matrix, numSelect):
        from itertools import combinations
        n = len(matrix[0])
        rows = [sum(v<<i for i,v in enumerate(row)) for row in matrix]
        best = 0
        for cols in combinations(range(n),numSelect):
            mask = sum(1<<i for i in cols)
            best = max(best,sum(r&mask==r for r in rows))
        return best
