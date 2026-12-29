class Solution:
    def countVisitedNodes(self, edges):
        n = len(edges)
        deg = [0]*n
        for v in edges:
            deg[v] += 1
        q = [i for i in range(n) if not deg[i]]
        for i in q:
            j = edges[i]
            deg[j] -= 1
            if not deg[j]:
                q.append(j)
        ans = [0]*n
        for i in range(n):
            if deg[i]:
                cycle = []
                while deg[i]:
                    cycle.append(i)
                    deg[i] = 0
                    i = edges[i]
                for v in cycle:
                    ans[v] = len(cycle)
        for i in reversed(q):
            ans[i] = ans[edges[i]]+1
        return ans
