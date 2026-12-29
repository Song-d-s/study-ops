class Solution:
    def adjToMat(self, adj):
        n=len(adj)
        mat=[[0]*n for _ in adj]
        for i,row in enumerate(adj):
            for v in row: mat[i][v]=1
        return mat
