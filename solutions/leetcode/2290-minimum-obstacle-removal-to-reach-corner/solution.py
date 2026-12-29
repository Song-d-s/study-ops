class Solution:
    def minimumObstacles(self, grid):
        from collections import deque
        m,n = len(grid),len(grid[0])
        q = deque([(0,0,0)])
        seen = {(0,0)}
        while q:
            i,j,d = q.popleft()
            if i==m-1 and j==n-1:
                return d
            for x,y in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                if 0<=x<m and 0<=y<n and (x,y) not in seen:
                    seen.add((x,y))
                    if grid[x][y]:
                        q.append((x,y,d+1))
                    else:
                        q.appendleft((x,y,d))
        return -1
