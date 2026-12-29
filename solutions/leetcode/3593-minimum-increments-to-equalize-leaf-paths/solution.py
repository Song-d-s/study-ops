class Solution:
    def minIncrease(self, n, edges, cost):
        graph = [[] for _ in cost]
        for a,b in edges:
            graph[a].append(b)
            graph[b].append(a)
        parent = [-1]*n
        order = [0]
        for u in order:
            for v in graph[u]:
                if v!=parent[u]:
                    order.append(v)
                    parent[v] = u
        ans = 0
        for u in reversed(order):
            vals = [cost[v] for v in graph[u] if v!=parent[u]]
            peak = max(vals,default=0)
            ans += sum(x<peak for x in vals)
            cost[u] += peak
        return ans
