class Solution:
    def treeQueries(self, n, edges, queries):
        g = [[] for _ in range(n+1)]
        for a,b,w in edges:
            g[a].append((b,w))
            g[b].append((a,w))
        start,end,weight,dist,bit = [[0]*(n+2) for _ in range(5)]
        stack = [(1,0)]
        t = 0
        while stack:
            i,p = stack.pop()
            if p<0:
                end[i] = t
                continue
            t += 1
            start[i] = t
            stack.append((i,-1))
            for j,w in g[i]:
                if j!=p:
                    weight[j] = w
                    dist[j] = dist[i]+w
                    stack.append((j,i))
        def add(i,v):
            while i<=n:
                bit[i] += v
                i += i&-i
        ans = []
        for q in queries:
            if q[0]==1:
                _,a,b,w = q
                x = a if start[a]>start[b] else b
                add(start[x],w-weight[x])
                add(end[x]+1,weight[x]-w)
                weight[x] = w
            else:
                i,v = start[q[1]],dist[q[1]]
                while i:
                    v += bit[i]
                    i -= i&-i
                ans.append(v)
        return ans
