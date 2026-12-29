class Solution:
    def numberOfSets(self, n, maxDistance, roads):
        g = [[float('inf')]*n for _ in range(n)]
        for i in range(n):
            g[i][i] = 0
        for a,b,w in roads:
            g[a][b] = g[b][a] = min(g[a][b],w)
        ans = 0
        for mask in range(1<<n):
            nodes = [i for i in range(n) if mask>>i&1]
            d = [row[:] for row in g]
            for k in nodes:
                for i in nodes:
                    for j in nodes:
                        d[i][j] = min(d[i][j],d[i][k]+d[k][j])
            ans += all(d[i][j]<=maxDistance for i in nodes for j in nodes)
        return ans
