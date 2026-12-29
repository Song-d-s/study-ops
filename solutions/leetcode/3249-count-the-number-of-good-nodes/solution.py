class Solution:
    def countGoodNodes(self, edges):
        n = len(edges)+1
        graph = [[] for _ in range(n)]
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
        size = [1]*n
        ans = 0
        for u in reversed(order):
            sizes = [size[v] for v in graph[u] if v!=parent[u]]
            ans += len(set(sizes))<=1
            size[u] += sum(sizes)
        return ans
