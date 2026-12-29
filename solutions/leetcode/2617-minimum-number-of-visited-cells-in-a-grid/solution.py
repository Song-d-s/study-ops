class Solution:
    def minimumVisitedCells(self, grid):
        from heapq import heappush,heappop
        cols = [[] for _ in grid[0]]
        for i,row in enumerate(grid):
            h = []
            for j,x in enumerate(row):
                v = cols[j]
                while h and h[0][1]<j:
                    heappop(h)
                while v and v[0][1]<i:
                    heappop(v)
                dist = 1 if i+j==0 else float('inf')
                if h:
                    dist = min(dist,h[0][0]+1)
                if v:
                    dist = min(dist,v[0][0]+1)
                if x and dist<float('inf'):
                    heappush(h,(dist,j+x))
                    heappush(v,(dist,i+x))
        return dist if dist<float('inf') else -1
