class Solution:
    def largest1BorderedSquare(self,grid):
        m,n=len(grid),len(grid[0])
        up=[[0]*(n+1) for _ in range(m+1)]
        left=[[0]*(n+1) for _ in range(m+1)]
        best=0
        for i in range(1,m+1):
            for j in range(1,n+1):
                if not grid[i-1][j-1]: continue
                up[i][j]=up[i-1][j]+1
                left[i][j]=left[i][j-1]+1
                k=min(up[i][j],left[i][j])
                while k>best:
                    if up[i][j-k+1]>=k and left[i-k+1][j]>=k:
                        best=k
                        break
                    k-=1
        return best*best
