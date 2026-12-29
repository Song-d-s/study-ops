class Solution:
    def shortestBridge(self,grid):
        from collections import deque
        n=len(grid)
        def adj(i,j):
            for a,b in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                if 0<=a<n and 0<=b<n: yield a,b
        i=next(i for i,row in enumerate(grid) if 1 in row)
        start=(i,grid[i].index(1))
        stack=[start]
        seen={start}
        while stack:
            for x,y in adj(*stack.pop()):
                if (x,y) not in seen and grid[x][y]:
                    seen.add((x,y))
                    stack.append((x,y))
        q=deque((x,y,0) for x,y in seen)
        while q:
            i,j,d=q.popleft()
            for x,y in adj(i,j):
                if (x,y) in seen: continue
                if grid[x][y]: return d
                seen.add((x,y))
                q.append((x,y,d+1))
