class Solution:
    def findMaxValue(self, mat):
        n = len(mat)
        low = [float('inf')]*n
        ans = -float('inf')
        for row in mat:
            for j in range(1,n):
                ans = max(ans,row[j]-low[j-1])
            v = row[0]
            for j,x in enumerate(row):
                v = min(v,x,low[j])
                low[j] = v
        return ans
