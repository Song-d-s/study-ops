class Solution:
    def minimumTime(self, grid):
        from heapq import heappop,heappush
        if min(grid[0][1],grid[1][0])>1:
            return -1
        m,n = len(grid),len(grid[0])
        q = [(0,0,0)]
        seen = {(0,0)}
        while q:
            t,i,j = heappop(q)
            if i==m-1 and j==n-1:
                return t
            for x,y in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                if 0<=x<m and 0<=y<n and (x,y) not in seen:
                    seen.add((x,y))
                    a = max(t+1,grid[x][y])
                    heappush(q,(a+(a-t-1)%2,x,y))
        return -1
