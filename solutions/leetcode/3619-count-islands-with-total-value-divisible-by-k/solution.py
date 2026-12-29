class Solution:
    def countIslands(self, grid, k):
        m,n = len(grid),len(grid[0])
        ans = 0
        for i in range(m):
            for j in range(n):
                if not grid[i][j]:
                    continue
                total = grid[i][j]
                grid[i][j] = 0
                stack = [(i,j)]
                while stack:
                    r,c = stack.pop()
                    for a,b in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
                        if 0<=a<m and 0<=b<n and grid[a][b]:
                            total += grid[a][b]
                            grid[a][b] = 0
                            stack.append((a,b))
                ans += total%k==0
        return ans
