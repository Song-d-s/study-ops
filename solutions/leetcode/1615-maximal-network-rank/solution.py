class Solution:
    def maximalNetworkRank(self,n,roads):
        adj=[set() for _ in range(n)]
        for a,b in roads:
            adj[a].add(b)
            adj[b].add(a)
        best=0
        for i in range(n):
            for j in range(i):
                best=max(best,len(adj[i])+len(adj[j])-(j in adj[i]))
        return best
