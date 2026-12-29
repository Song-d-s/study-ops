class Solution:
    def goodSubsetofBinaryMatrix(self, grid):
        seen = {}
        for i,row in enumerate(grid):
            mask = sum(x<<j for j,x in enumerate(row))
            if not mask:
                return [i]
            for other,j in seen.items():
                if not other&mask:
                    return [j,i]
            seen[mask] = i
        return []
