class Solution:
    def subMatrixSum(self, mat, query):
        p=[[0]*(len(mat[0])+1)]
        for row in mat:
            cur=[0]
            total=0
            for j,x in enumerate(row,1):
                total+=x
                cur.append(total+p[-1][j])
            p.append(cur)
        return [p[c+1][d+1]-p[a][d+1]-p[c+1][b]+p[a][b] for a,b,c,d in query]
