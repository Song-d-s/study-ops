class Solution:
    def lenOfVDiagonal(self, grid):
        m,n = len(grid),len(grid[0])
        dirs = [(1,1),(1,-1),(-1,-1),(-1,1)]
        ans = 0
        for k,(x,y) in enumerate(dirs):
            turn = [[1]*n for _ in grid]
            straight = [[1]*n for _ in grid]
            for a,b,dp in [(*dirs[(k+1)%4],turn),(x,y,straight)]:
                for i in (range(m-1,-1,-1) if a==1 else range(m)):
                    u = i+a
                    for j in range(n):
                        v = j+b
                        want = 0 if grid[i][j]==2 else 2
                        if 0<=u<m and 0<=v<n and grid[u][v]==want:
                            length = dp[u][v]
                            if dp is straight:
                                length = max(length,turn[u][v])
                            dp[i][j] = length+1
                        if dp is straight and grid[i][j]==1:
                            ans = max(ans,dp[i][j])
        return ans
