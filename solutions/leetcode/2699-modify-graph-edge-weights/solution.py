class Solution:
    def modifiedGraphEdges(self, n, edges, source, destination, target):
        from heapq import heappush,heappop
        adj = [[] for _ in range(n)]
        for i,(u,v,w) in enumerate(edges):
            adj[u].append((v,i))
            adj[v].append((u,i))
        def distances(start,base=None):
            d = [float('inf')]*n
            d[start] = 0
            q = [(0,start)]
            while q:
                cost,u = heappop(q)
                if cost!=d[u]:
                    continue
                for v,i in adj[u]:
                    w = edges[i][2]
                    if w==-1:
                        w = 1
                        if base is not None:
                            w = max(1,target-cost-base[v])
                            edges[i][2] = w
                    if cost+w<d[v]:
                        d[v] = cost+w
                        heappush(q,(d[v],v))
            return d
        base = distances(destination)
        if base[source]>target:
            return []
        if distances(source,base)[destination]!=target:
            return []
        return edges
