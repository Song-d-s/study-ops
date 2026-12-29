class Solution:
    def minimumSum(self, grid):
        from functools import cache
        def solve(g):
            m,n = len(g),len(g[0])
            @cache
            def area(a,b,c,d):
                top,left,bottom,right = m,n,-1,-1
                for i in range(a,b):
                    for j in range(c,d):
                        if g[i][j]:
                            top,left = min(top,i),min(left,j)
                            bottom,right = max(bottom,i),max(right,j)
                if bottom<0:
                    return 10000
                return (bottom-top+1)*(right-left+1)
            ans = m*n
            for i in range(1,m):
                for j in range(i+1,m):
                    v = area(0,i,0,n)+area(i,j,0,n)+area(j,m,0,n)
                    ans = min(ans,v)
                for j in range(1,n):
                    a = area(0,i,0,n)+area(i,m,0,j)+area(i,m,j,n)
                    b = area(i,m,0,n)+area(0,i,0,j)+area(0,i,j,n)
                    ans = min(ans,a,b)
            return ans
        return min(solve(grid),solve(list(zip(*grid))))
