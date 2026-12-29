class Solution:
    def nearestExit(self,maze,entrance):
        from collections import deque
        m,n=len(maze),len(maze[0])
        i,j=entrance
        q=deque([(i,j,0)])
        maze[i][j]='+'
        while q:
            i,j,d=q.popleft()
            if d and (i in (0,m-1) or j in (0,n-1)): return d
            for x,y in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                if 0<=x<m and 0<=y<n and maze[x][y]=='.':
                    maze[x][y]='+'
                    q.append((x,y,d+1))
        return -1
