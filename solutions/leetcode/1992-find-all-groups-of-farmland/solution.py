class Solution:
    def findFarmland(self, land):
        m,n = len(land),len(land[0])
        result = []
        for r in range(m):
            for c in range(n):
                if not land[r][c] or (r and land[r-1][c]) or (c and land[r][c-1]):
                    continue
                bottom,right = r,c
                while bottom+1<m and land[bottom+1][c]:
                    bottom += 1
                while right+1<n and land[r][right+1]:
                    right += 1
                result.append([r,c,bottom,right])
        return result
