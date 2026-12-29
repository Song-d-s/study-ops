class Solution:
    def rotateGrid(self,grid,k):
        m,n=len(grid),len(grid[0])
        for i in range(min(m,n)//2):
            coords=[(i,j) for j in range(i,n-i-1)]
            coords.extend((j,n-1-i) for j in range(i,m-i-1))
            coords.extend((m-1-i,j) for j in range(n-1-i,i,-1))
            coords.extend((j,i) for j in range(m-1-i,i,-1))
            a=[grid[x][y] for x,y in coords]
            for j,(x,y) in enumerate(coords): grid[x][y]=a[(j+k)%len(a)]
        return grid
