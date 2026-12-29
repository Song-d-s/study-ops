class Solution:
    def prefixSum2D(self, mat, queries):
        p=[[0]*(len(mat[0])+1)]
        for row in mat:
            cur=[0]
            acc=0
            for i,x in enumerate(row,1):
                acc+=x
                cur.append(acc+p[-1][i])
            p.append(cur)
        return [p[c+1][d+1]+p[a][b]-p[a][d+1]-p[c+1][b] for a,b,c,d in queries]
