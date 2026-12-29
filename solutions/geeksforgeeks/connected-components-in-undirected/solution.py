class Solution:
    def getComponents(self, V, edges):
        p = list(range(V))
        def find(x):
            while x!=p[x]:
                p[x] = p[p[x]]
                x = p[x]
            return x
        for a,b in edges:
            p[find(a)] = find(b)
        groups = {}
        for x in range(V):
            groups.setdefault(find(x),[]).append(x)
        return list(groups.values())
