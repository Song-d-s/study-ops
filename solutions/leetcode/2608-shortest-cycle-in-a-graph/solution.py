class Solution:
    def findShortestCycle(self, n, edges):
        g = [[] for _ in range(n)]
        for a,b in edges:
            g[a].append(b)
            g[b].append(a)
        ans = n+1
        for start in range(n):
            d = [-1]*n
            d[start] = 0
            q = [(start,-1)]
            for i,p in q:
                if 2*d[i]>=ans:
                    break
                for j in g[i]:
                    if d[j]<0:
                        d[j] = d[i]+1
                        q.append((j,i))
                    elif j!=p:
                        ans = min(ans,d[i]+d[j]+1)
        return ans if ans<=n else -1
