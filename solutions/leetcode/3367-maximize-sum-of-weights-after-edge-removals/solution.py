class Solution:
    def maximizeSumOfWeights(self, edges, k):
        from heapq import nlargest
        n = len(edges)+1
        g = [[] for _ in range(n)]
        for a,b,w in edges:
            g[a].append((b,w))
            g[b].append((a,w))
        q = [(0,-1)]
        for i,p in q:
            for j,w in g[i]:
                if j!=p:
                    q.append((j,i))
        free,used = [0]*n,[0]*n
        for i,p in reversed(q):
            gains = []
            total = 0
            for j,w in g[i]:
                if j!=p:
                    total += free[j]
                    v = used[j]+w-free[j]
                    if v>0:
                        gains.append(v)
            top = nlargest(k,gains)
            free[i] = total+sum(top)
            used[i] = free[i]-(top[-1] if len(top)==k else 0)
        return free[0]
