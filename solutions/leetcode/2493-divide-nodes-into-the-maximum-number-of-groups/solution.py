class Solution:
    def magnificentSets(self, n, edges):
        g = [[] for _ in range(n+1)]
        for u,v in edges:
            g[u].append(v)
            g[v].append(u)
        remaining = set(range(1,n+1))
        ans = 0
        while remaining:
            component = [remaining.pop()]
            for i in component:
                for j in g[i]:
                    if j in remaining:
                        remaining.remove(j)
                        component.append(j)
            best = 0
            for x in component:
                d = {x:1}
                q = [x]
                for i in q:
                    for j in g[i]:
                        if j not in d:
                            d[j] = d[i]+1
                            q.append(j)
                        elif d[i]==d[j]:
                            return -1
                best = max(best,d[q[-1]])
            ans += best
        return ans
