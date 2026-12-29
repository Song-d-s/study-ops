class Solution:
    def minFallingPathSum(self, mat):
        dp=mat[0]
        for row in mat[1:]:
            prev=[float('inf')]+dp+[float('inf')]
            dp=[x+min(prev[i:i+3]) for i,x in enumerate(row)]
        return min(dp)
