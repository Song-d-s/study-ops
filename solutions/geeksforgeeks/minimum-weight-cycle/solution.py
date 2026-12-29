class Solution:
    def findMinCycle(self, adj):
        from heapq import heappush,heappop
        n = len(adj)
        ans = 10**9
        for s in range(n):
            d = [10**9]*n
            par = [-1]*n
            d[s] = 0
            q = [(0,s)]
            while q:
                cost,u = heappop(q)
                if cost!=d[u]: continue
                if cost>=ans: break
                for v,w in adj[u]:
                    if v<s: continue
                    if cost+w<d[v]:
                        par[v]=u
                        d[v]=cost+w
                        heappush(q,(d[v],v))
                    elif par[u]!=v and par[v]!=u:
                        ans=min(ans,cost+w+d[v])
        return ans
