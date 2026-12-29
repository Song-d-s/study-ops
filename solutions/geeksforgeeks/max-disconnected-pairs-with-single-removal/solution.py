class Solution:
    def maxCities(self, roads, n):
        g=[[] for _ in range(n)]
        for a,b in roads:
            g[a].append(b)
            g[b].append(a)
        par=[-1]*n
        q=[0]
        for x in q:
            for y in g[x]:
                if y!=par[x]:
                    par[y]=x
                    q.append(y)
        size=[1]*n
        score=[0]*n
        for x in reversed(q[1:]):
            y=par[x]
            size[y]+=size[x]
            score[y]+=size[x]*(n-size[y])
        return max(score)
