class Solution:
    def maxRectangleArea(self, xCoord, yCoord):
        points = sorted(zip(xCoord,yCoord))
        ys = {v:i for i,v in enumerate(sorted(set(yCoord)))}
        n = len(ys)
        tree = [-1]*(2*n)
        def query(l,r):
            l += n
            r += n
            best = -1
            while l<r:
                if l&1:
                    best = max(best,tree[l])
                    l += 1
                if r&1:
                    r -= 1
                    best = max(best,tree[r])
                l //= 2
                r //= 2
            return best
        prev = {}
        ans = -1
        from itertools import groupby
        for x,col in groupby(points,key=lambda p:p[0]):
            row = [y for _,y in col]
            for a,b in zip(row,row[1:]):
                if (a,b) in prev:
                    l = prev[a,b]
                    if query(ys[a],ys[b]+1)==l:
                        ans = max(ans,(x-l)*(b-a))
                prev[a,b] = x
            for y in row:
                i = n+ys[y]
                while i:
                    tree[i] = x
                    i //= 2
        return ans
