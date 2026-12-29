class Solution:
    def fillTile(self, grid):
        n=len(grid)
        x,y=next((i,row.index(-1)) for i,row in enumerate(grid) if -1 in row)
        num=0
        def fill(i,j,w,x,y):
            nonlocal num
            if w<=1: return
            h=w//2
            num+=1
            label=num
            for a in range(2):
                for b in range(2):
                    r,c=i+a*h,j+b*h
                    if r<=x<r+h and c<=y<c+h:
                        fill(r,c,h,x,y)
                    else:
                        u,v=i+h-1+a,j+h-1+b
                        grid[u][v]=label
                        fill(r,c,h,u,v)
        fill(0,0,n,x,y)
