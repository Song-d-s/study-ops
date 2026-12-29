class Solution:
    def shortestPathBinaryMatrix(self,grid):
        from collections import deque
        n=len(grid)
        if grid[0][0] or grid[-1][-1]: return -1
        q=deque([(0,0,1)])
        grid[0][0]=1
        while q:
            i,j,d=q.popleft()
            if i==j==n-1: return d
            for x in range(max(i-1,0),min(n,i+2)):
                for y in range(max(j-1,0),min(n,j+2)):
                    if not grid[x][y]:
                        grid[x][y]=1
                        q.append((x,y,d+1))
        return -1
