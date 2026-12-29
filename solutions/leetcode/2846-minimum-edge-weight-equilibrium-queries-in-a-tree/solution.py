class Solution:
    def minOperationsQueries(self, n, edges, queries):
        g = [[] for _ in range(n)]
        for u,v,w in edges:
            g[u].append((v,w))
            g[v].append((u,w))
        parent = [0]*n
        depth = [0]*n
        counts = [[0]*27 for _ in range(n)]
        q = [0]
        for u in q:
            for v,w in g[u]:
                if v!=parent[u]:
                    parent[v] = u
                    depth[v] = depth[u]+1
                    counts[v] = counts[u].copy()
                    counts[v][w] += 1
                    q.append(v)
        up = [parent]
        for _ in range(n.bit_length()):
            prev = up[-1]
            up.append([prev[p] for p in prev])
        def lca(a,b):
            if depth[a]<depth[b]:
                a,b = b,a
            d = depth[a]-depth[b]
            for i,row in enumerate(up):
                if d>>i&1:
                    a = row[a]
            if a==b:
                return a
            for row in reversed(up):
                if row[a]!=row[b]:
                    a,b = row[a],row[b]
            return parent[a]
        ans = []
        for a,b in queries:
            c = lca(a,b)
            f = [x+y-2*z for x,y,z in zip(counts[a],counts[b],counts[c])]
            ans.append(sum(f)-max(f))
        return ans
