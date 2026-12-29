class Solution:
    def maxChocolate(self, grid):
        m = len(grid[0])
        dp = {(0,m-1):grid[0][0]+grid[0][-1]}
        for row in grid[1:]:
            nxt = {}
            for (i,j),v in dp.items():
                for a in range(max(0,i-1),min(m,i+2)):
                    for b in range(max(a,j-1),min(m,j+2)):
                        score = v+row[a]+(row[b] if a!=b else 0)
                        if score>nxt.get((a,b),-1): nxt[a,b]=score
            dp = nxt
        return max(dp.values())
