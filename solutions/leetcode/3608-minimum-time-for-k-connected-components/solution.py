class Solution:
    def minTime(self, n, edges, k):
        parent = list(range(n))
        def find(i):
            while i!=parent[i]:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i
        count = n
        for u,v,t in sorted(edges,key=lambda e:-e[2]):
            a,b = find(u),find(v)
            if a!=b:
                parent[a] = b
                count -= 1
                if count<k:
                    return t
        return 0
