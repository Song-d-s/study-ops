class Solution:
    def maxDistance(self, adj, src):
        n=len(adj)
        deg=[0]*n
        for row in adj:
            for v,w in row: deg[v]+=1
        q=[i for i in range(n) if not deg[i]]
        neg=-(1<<31)
        d=[neg]*n
        d[src]=0
        for u in q:
            for v,w in adj[u]:
                if d[u]!=neg: d[v]=max(d[v],d[u]+w)
                deg[v]-=1
                if not deg[v]: q.append(v)
        return d
