class Solution:
    def minimumCost(self, n, edges, query):
        p = list(range(n))
        def root(x):
            while p[x]!=x:
                p[x] = p[p[x]]
                x = p[x]
            return x
        for a,b,w in edges:
            p[root(a)] = root(b)
        cost = [-1]*n
        for a,b,w in edges:
            cost[root(a)] &= w
        return [cost[root(a)] if root(a)==root(b) else -1 for a,b in query]
