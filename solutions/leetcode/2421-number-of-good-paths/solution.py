class Solution:
    def numberOfGoodPaths(self, vals, edges):
        n = len(vals)
        p = list(range(n))
        count = [1]*n
        def root(x):
            while x!=p[x]:
                p[x] = p[p[x]]
                x = p[x]
            return x
        ans = n
        for u,v in sorted(edges,key=lambda e:max(vals[e[0]],vals[e[1]])):
            a,b = root(u),root(v)
            if vals[a]>vals[b]:
                a,b = b,a
            if vals[a]==vals[b]:
                ans += count[a]*count[b]
                count[b] += count[a]
            p[a] = b
        return ans
