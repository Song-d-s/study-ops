class Solution:
    def closedIsland(self,grid):
        m,n=len(grid),len(grid[0])
        ans=0
        for i in range(m):
            for j in range(n):
                if grid[i][j]: continue
                stack=[(i,j)]
                grid[i][j]=1
                ok=True
                while stack:
                    x,y=stack.pop()
                    for a,b in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                        if not (0<=a<m and 0<=b<n): ok=False
                        elif not grid[a][b]:
                            grid[a][b]=1
                            stack.append((a,b))
                ans+=ok
        return ans
