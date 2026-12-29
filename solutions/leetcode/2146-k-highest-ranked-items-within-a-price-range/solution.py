class Solution:
    def highestRankedKItems(self, grid, pricing, start, k):
        from collections import deque
        m,n = len(grid),len(grid[0])
        queue = deque([(*start,0)])
        seen = {tuple(start)}
        items = []
        while queue:
            r,c,d = queue.popleft()
            price = grid[r][c]
            if pricing[0]<=price<=pricing[1]:
                items.append((d,price,r,c))
            for a,b in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
                if 0<=a<m and 0<=b<n and grid[a][b] and (a,b) not in seen:
                    seen.add((a,b))
                    queue.append((a,b,d+1))
        return [[r,c] for _,_,r,c in sorted(items)[:k]]
