class Solution:
    def longestCycle(self, adj):
        seen = [0]*len(adj)
        t = 1
        ans = -1
        for u in range(len(adj)):
            start = t
            while u!=-1 and not seen[u]:
                seen[u] = t
                t += 1
                u = adj[u][0] if adj[u] else -1
            if u!=-1 and seen[u]>=start: ans=max(ans,t-seen[u])
        return ans
