class Solution:
    def findDelayTime(self, adj, src):
        from heapq import heappush,heappop
        q=[(0,src)]
        dist=[float('inf')]*len(adj)
        dist[src]=0
        while q:
            d,u=heappop(q)
            if d!=dist[u]: continue
            for v,w in adj[u]:
                if d+w<dist[v]:
                    dist[v]=d+w
                    heappush(q,(d+w,v))
        ans=max(dist)
        return -1 if ans==float('inf') else ans
