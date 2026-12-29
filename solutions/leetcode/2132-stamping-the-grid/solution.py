class Solution:
    def possibleToStamp(self, grid, stampHeight, stampWidth):
        h,w = stampHeight,stampWidth
        m,n = len(grid),len(grid[0])
        p = [[0]*(n+1) for _ in range(m+1)]
        d = [[0]*(n+1) for _ in range(m+1)]
        for i in range(m):
            for j in range(n):
                p[i+1][j+1] = grid[i][j]+p[i][j+1]+p[i+1][j]-p[i][j]
        for i in range(m-h+1):
            for j in range(n-w+1):
                if p[i+h][j+w]+p[i][j]==p[i+h][j]+p[i][j+w]:
                    d[i][j] += 1
                    d[i+h][j] -= 1
                    d[i][j+w] -= 1
                    d[i+h][j+w] += 1
        for i in range(m):
            for j in range(n):
                if i:
                    d[i][j] += d[i-1][j]
                if j:
                    d[i][j] += d[i][j-1]
                if i and j:
                    d[i][j] -= d[i-1][j-1]
                if not grid[i][j] and not d[i][j]:
                    return False
        return True
