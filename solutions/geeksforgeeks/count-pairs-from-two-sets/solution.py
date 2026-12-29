class Solution:
    def countPairs(self, n, pairs):
        p = list(range(n))
        size = [1]*n
        def find(x):
            while x!=p[x]:
                p[x]=p[p[x]]
                x=p[x]
            return x
        ans = n*(n-1)//2
        for u,v in pairs:
            x,y = find(u),find(v)
            if x==y: continue
            if size[x]<size[y]: x,y=y,x
            ans -= size[x]*size[y]
            size[x] += size[y]
            p[y]=x
        return ans
