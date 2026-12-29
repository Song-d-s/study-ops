class Solution:
    def countVertex(self, n, edges):
        adj = [[] for _ in range(n+1)]
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        par = [0]*(n+1)
        order = [1]
        for u in order:
            for v in adj[u]:
                if v!=par[u]:
                    par[v]=u
                    order.append(v)
        yes,no = [1]*(n+1),[0]*(n+1)
        for v in reversed(order[1:]):
            yes[par[v]] += min(yes[v],no[v])
            no[par[v]] += yes[v]
        return min(yes[1],no[1])
