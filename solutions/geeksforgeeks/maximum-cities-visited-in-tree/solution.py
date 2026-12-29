class Solution:
    def maxCities(self, loc, roads, k):
        n = len(loc)
        g = [[] for _ in range(n+1)]
        for x,y in roads:
            if abs(loc[x-1]-loc[y-1])<=k:
                g[x].append(y); g[y].append(x)
        par = [0]*(n+1)
        depth = [1]*(n+1)
        ans = 1
        for root in range(1,n+1):
            if par[root]: continue
            q = [root]
            for x in q:
                for y in g[x]:
                    if y!=par[x]: par[y]=x; q.append(y)
            for y in reversed(q[1:]):
                x = par[y]
                ans = max(ans,depth[x]+depth[y])
                depth[x] = max(depth[x],1+depth[y])
        return ans
