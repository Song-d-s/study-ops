class Solution:
    def colorBorder(self,grid,row,col,color):
        m,n=len(grid),len(grid[0])
        seen={(row,col)}
        stack=[(row,col)]
        edge=[]
        while stack:
            i,j=stack.pop()
            for a,b in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)):
                if not (0<=a<m and 0<=b<n) or grid[a][b]!=grid[i][j]:
                    edge.append((i,j))
                elif (a,b) not in seen:
                    seen.add((a,b))
                    stack.append((a,b))
        for i,j in edge: grid[i][j]=color
        return grid
