class Solution:
    def regionsBySlashes(self,grid):
        n=len(grid)
        p=list(range(4*n*n))
        def root(i):
            while i!=p[i]:
                p[i]=p[p[i]]
                i=p[i]
            return i
        def join(i,j):
            p[root(i)]=root(j)
        for i,row in enumerate(grid):
            for j,c in enumerate(row):
                a=4*(i*n+j)
                if i: join(a,a-4*n+2)
                if j: join(a+3,a-3)
                if c!='/':
                    join(a,a+1)
                    join(a+2,a+3)
                if c!=chr(92):
                    join(a,a+3)
                    join(a+1,a+2)
        return len({root(i) for i in range(len(p))})
