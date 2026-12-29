class Solution:
    def checkValidGrid(self, grid):
        if grid[0][0]!=0:
            return False
        n = len(grid)
        pos = [None]*(n*n)
        for i,row in enumerate(grid):
            for j,x in enumerate(row):
                pos[x] = i,j
        return all((a-c)**2+(b-d)**2==5 for (a,b),(c,d) in zip(pos,pos[1:]))
