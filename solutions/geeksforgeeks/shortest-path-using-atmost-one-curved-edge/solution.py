class Solution:
    def shortestPath(self, V, a, b, edges):
        from heapq import heappush,heappop
        adj = [[] for _ in range(V)]
        for u,v,w,c in edges:
            adj[u].append((v,w))
            adj[v].append((u,w))
        def dist(s):
            d = [float('inf')]*V
            d[s] = 0
            q = [(0,s)]
            while q:
                x,u = heappop(q)
                if x!=d[u]: continue
                for v,w in adj[u]:
                    if x+w<d[v]:
                        d[v]=x+w
                        heappush(q,(d[v],v))
            return d
        l,r = dist(a),dist(b)
        ans = l[b]
        for u,v,w,c in edges:
            ans = min(ans,l[u]+c+r[v],l[v]+c+r[u])
        return -1 if ans==float('inf') else ans
