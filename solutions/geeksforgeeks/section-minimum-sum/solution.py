class Solution:
    def sectionMinSum(self, mat, queries):
        n,m=len(mat),len(mat[0])
        ans=[0]*len(queries)
        byrow=[[] for _ in mat]
        for idx,(r,c) in enumerate(queries):
            byrow[r-1].append((idx,c-1))
        for rows in (range(n),range(n-1,-1,-1)):
            left=[0]*m
            right=[0]*m
            for i in rows:
                for idx,c in byrow[i]:
                    if c: ans[idx]+=left[c-1]
                    if c+1<m: ans[idx]+=right[c+1]
                best=100001
                for j,x in enumerate(mat[i]):
                    best=min(best,x,left[j] or 100001)
                    left[j]=best
                best=100001
                for j in range(m-1,-1,-1):
                    best=min(best,mat[i][j],right[j] or 100001)
                    right[j]=best
        return ans
