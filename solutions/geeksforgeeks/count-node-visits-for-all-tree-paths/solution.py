class Solution:
    def countVisits(self, n, edges, queries):
        g = [[] for _ in range(n+1)]
        for x,y in edges: g[x].append(y); g[y].append(x)
        p = [0]*(n+1); d = p[:]; ans = p[:]; q = [1]
        for x in q:
            for y in g[x]:
                if y!=p[x]: p[y]=x; d[y]=d[x]+1; q.append(y)
        up = [p]
        for _ in range(n.bit_length()): up.append([up[-1][x] for x in up[-1]])
        for x,y in queries:
            ans[x]+=1; ans[y]+=1
            if d[x]<d[y]: x,y=y,x
            for i,a in enumerate(up):
                if (d[x]-d[y]) & (1<<i): x=a[x]
            if x!=y:
                for a in reversed(up):
                    if a[x]!=a[y]: x,y=a[x],a[y]
                x=p[x]
            ans[x]-=1; ans[p[x]]-=1
        for x in reversed(q): ans[p[x]]+=ans[x]
        return ans[1:]
