class Solution:
    def maximumScore(self, scores, edges):
        from heapq import nlargest
        adj = [[] for _ in scores]
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        top = [nlargest(3,row,key=scores.__getitem__) for row in adj]
        best = -1
        for u,v in edges:
            for x in top[u]:
                for y in top[v]:
                    if x!=v and y!=u and x!=y:
                        s = scores[x]+scores[y]+scores[u]+scores[v]
                        best = max(best,s)
        return best
