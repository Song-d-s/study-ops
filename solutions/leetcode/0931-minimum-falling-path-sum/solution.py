class Solution:
    def minFallingPathSum(self,matrix):
        d=matrix[0]
        for row in matrix[1:]:
            d=[x+min(d[max(0,i-1):i+2]) for i,x in enumerate(row)]
        return min(d)
