class Solution:
    def processQueries(self, c, connections, queries):
        graph = [[] for _ in range(c+1)]
        for a,b in connections:
            graph[a].append(b)
            graph[b].append(a)
        group = [None]*(c+1)
        for i in range(1,c+1):
            if group[i] is not None:
                continue
            nodes = [i]
            group[i] = nodes
            for u in nodes:
                for v in graph[u]:
                    if group[v] is None:
                        group[v] = nodes
                        nodes.append(v)
            nodes.sort(reverse=True)
        online = [True]*(c+1)
        ans = []
        for kind,x in queries:
            if kind==2:
                online[x] = False
            elif online[x]:
                ans.append(x)
            else:
                nodes = group[x]
                while nodes and not online[nodes[-1]]:
                    nodes.pop()
                ans.append(nodes[-1] if nodes else -1)
        return ans
