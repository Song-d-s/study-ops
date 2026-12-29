class Solution:
    def placedCoins(self, edges, cost):
        adj = [[] for _ in cost]
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        q = [(0,-1)]
        for i,p in q:
            for j in adj[i]:
                if j!=p:
                    q.append((j,i))
        vals = [[x] for x in cost]
        ans = [1]*len(cost)
        for i,p in reversed(q):
            v = sorted(vals[i])
            if len(v)>=3:
                ans[i] = max(0,v[-1]*max(v[0]*v[1],v[-2]*v[-3]))
            if p>=0:
                vals[p].extend(v if len(v)<=5 else v[:2]+v[-3:])
        return ans
