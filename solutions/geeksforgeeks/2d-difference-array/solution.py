class Solution:
    def applyDiff2D(self, mat, opr):
        n,m=len(mat),len(mat[0])
        d=[[0]*(m+1) for _ in range(n+1)]
        for v,a,b,c,e in opr:
            d[a][b]+=v
            d[c+1][b]-=v
            d[a][e+1]-=v
            d[c+1][e+1]+=v
        cols=[0]*m
        for i,row in enumerate(mat):
            running=0
            for j in range(m):
                running+=d[i][j]
                cols[j]+=running
                row[j]+=cols[j]
        return mat
