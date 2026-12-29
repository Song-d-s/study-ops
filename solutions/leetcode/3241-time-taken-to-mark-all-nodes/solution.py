class Solution:
    def timeTaken(self, edges):
        n = len(edges)+1
        g = [[] for _ in range(n)]
        for a,b in edges:
            g[a].append(b)
            g[b].append(a)
        q = [(0,-1)]
        for i,p in q:
            for j in g[i]:
                if j!=p:
                    q.append((j,i))
        best = [0]*n
        second = [0]*n
        source = [-1]*n
        for i,p in q[:0:-1]:
            d = best[i]+2-i%2
            if d>best[p]:
                second[p],best[p],source[p] = best[p],d,i
            else:
                second[p] = max(second[p],d)
        up = [0]*n
        for i,p in q[1:]:
            down = second[p] if source[p]==i else best[p]
            up[i] = max(up[p],down)+2-p%2
        return list(map(max,up,best))
