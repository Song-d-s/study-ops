class Solution:
    def findMaxFlow(self, V, edges):
        import sys, collections; sys.setrecursionlimit(10000); s,t,ans = 1,V,0
        g = [collections.defaultdict(int) for _ in range(V+1)]
        for x,y,w in edges: g[x][y]+=w
        def push(x,f):
            if x==t: return f
            while it[x]:
                y=it[x].pop()
                if g[x][y] and level.get(y)==level[x]+1:
                    z = push(y,min(f,g[x][y]))
                    if z: g[x][y]-=z; g[y][x]+=z; it[x].append(y); return z
            return 0
        while True:
            level = {s:0}; q = [s]
            for x in q:
                for y,w in g[x].items():
                    if w and y not in level: level[y]=level[x]+1; q.append(y)
            if t not in level: break
            it = {x:list(g[x]) for x in q}
            while (val:=push(s,10**9)): ans+=val
        return ans
