class Solution:
    def minEdges(self, adj, u, v):
        d=[-1]*len(adj)
        d[u]=0
        q=[u]
        for x in q:
            if x==v: return d[x]
            for y in adj[x]:
                if d[y]==-1:
                    d[y]=d[x]+1
                    q.append(y)
        return -1
