class Solution:
    def minTime(self, grid):
        from heapq import heappop, heappush
        n = len(grid)
        q = [(grid[0][0],0,0)]
        grid[0][0] = -1
        t = 0
        while q:
            h,i,j = heappop(q)
            t = max(t,h)
            if i==j==n-1: return t
            for x,y in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)):
                if 0<=x<n and 0<=y<n and grid[x][y]>=0:
                    heappush(q,(grid[x][y],x,y))
                    grid[x][y] = -1
