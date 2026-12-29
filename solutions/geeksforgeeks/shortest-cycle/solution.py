class Solution:
    def shortCycle(self, adj):
        n = len(adj)
        ans = n+1
        for s in range(n):
            d = [-1]*n
            d[s] = 0
            q = [(s,-1)]
            for u,parent in q:
                if 2*d[u]>=ans: break
                for v in adj[u]:
                    if d[v]<0:
                        d[v]=d[u]+1
                        q.append((v,u))
                    elif v!=parent:
                        ans=min(ans,d[u]+d[v]+1)
                        if ans==3: return 3
        return ans if ans<=n else -1
