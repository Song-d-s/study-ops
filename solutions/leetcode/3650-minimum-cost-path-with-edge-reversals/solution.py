class Solution:
    def minCost(self, n, edges):
        import heapq
        graph = [[] for _ in range(n)]
        for a,b,w in edges:
            graph[a].append((b,w))
            graph[b].append((a,2*w))
        dist = [float('inf')]*n
        dist[0] = 0
        heap = [(0,0)]
        while heap:
            d,u = heapq.heappop(heap)
            if d!=dist[u]:
                continue
            if u==n-1:
                return d
            for v,w in graph[u]:
                if d+w<dist[v]:
                    dist[v] = d+w
                    heapq.heappush(heap,(d+w,v))
        return -1
