class Solution:
    def minCost(self, n, edges, k):
        if k>=n:
            return 0
        parent = list(range(n))
        def root(i):
            while parent[i]!=i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i
        for a,b,w in sorted(edges,key=lambda x:x[2]):
            x,y = root(a),root(b)
            if x!=y:
                parent[x] = y
                n -= 1
                if n==k:
                    return w
        return 0
