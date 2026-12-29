class Solution:
    def shortestPath(self, V, src, dest, edges):
        from heapq import heappush,heappop
        adj=[[] for _ in range(V)]
        for u,v,w in edges:
            adj[u].append((v,w))
            adj[v].append((u,w))
        d=[10**9]*V
        d[src]=0
        q=[(0,src)]
        while q:
            x,u=heappop(q)
            if u==dest: return x
            if x!=d[u]: continue
            for v,w in adj[u]:
                if x+w<d[v]:
                    d[v]=x+w
                    heappush(q,(d[v],v))
        return -1
