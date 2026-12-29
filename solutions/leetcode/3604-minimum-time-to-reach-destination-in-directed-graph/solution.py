class Solution:
    def minTime(self, n, edges):
        import heapq
        graph = [[] for _ in range(n)]
        for a,b,l,r in edges:
            graph[a].append((b,l,r))
        heap = [(0,0)]
        dist = [float('inf')]*n
        dist[0] = 0
        while heap:
            t,u = heapq.heappop(heap)
            if u==n-1:
                return t
            if t!=dist[u]:
                continue
            for v,l,r in graph[u]:
                d = max(t,l)+1
                if t<=r and d<dist[v]:
                    dist[v] = d
                    heapq.heappush(heap,(d,v))
        return -1
