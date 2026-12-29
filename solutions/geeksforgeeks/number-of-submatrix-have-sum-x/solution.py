class Solution:
    def countSquare(self, mat, x):
        n,m=len(mat),len(mat[0])
        p=[[0]*(m+1)]
        ans=0
        for i,row in enumerate(mat,1):
            cur=[0]
            total=0
            for j,v in enumerate(row,1):
                total+=v
                cur.append(total+p[-1][j])
                for k in range(1,min(i,j)+1):
                    top=p[i-k]
                    if cur[j]-cur[j-k]-top[j]+top[j-k]==x: ans+=1
            p.append(cur)
        return ans
