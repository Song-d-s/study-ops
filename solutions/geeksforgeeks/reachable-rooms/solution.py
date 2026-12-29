class Solution:
    def reachableRooms(self, n, gates):
        g = [[] for _ in range(n+1)]
        rev = [[] for _ in g]
        for x,y in gates:
            g[x].append(y); rev[y].append(x)
        def visit(graph,x,seen):
            q = [x]
            seen.add(x)
            for u in q:
                for v in graph[u]:
                    if v not in seen:
                        seen.add(v); q.append(v)
            return len(q)
        seen = set()
        for i in range(1,n+1):
            if i not in seen:
                root = i
                visit(rev,i,seen)
        if visit(rev,root,set())!=n: return 0
        return visit(g,root,set())
