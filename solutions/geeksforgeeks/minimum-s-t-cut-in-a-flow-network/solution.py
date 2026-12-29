class Solution:
    def minimumCut(self, a, s, t):
        g = [dict(enumerate(row)) for row in a]
        def push(x,f):
            if x==t: return f
            while it[x]:
                y=it[x].pop()
                if g[x][y] and level.get(y)==level[x]+1:
                    z = push(y,min(f,g[x][y]))
                    if z:
                        g[x][y]-=z; g[y][x]+=z
                        it[x].append(y); return z
            return 0
        while True:
            level = {s:0}; q = [s]
            for x in q:
                for y,w in g[x].items():
                    if w and y not in level: level[y]=level[x]+1; q.append(y)
            if t not in level: break
            it = {x:list(g[x]) for x in q}
            while push(s,10**9): pass
        return [[i,j] for i in q for j,w in enumerate(a[i]) if w and j not in level]
