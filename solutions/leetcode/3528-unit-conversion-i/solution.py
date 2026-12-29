class Solution:
    def baseUnitConversions(self, conversions):
        graph = [[] for _ in range(len(conversions)+1)]
        for a,b,c in conversions:
            graph[a].append((b,c))
        result = [1]*len(graph)
        stack = [0]
        while stack:
            u = stack.pop()
            for v,c in graph[u]:
                result[v] = result[u]*c%1000000007
                stack.append(v)
        return result
