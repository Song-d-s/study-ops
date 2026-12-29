class Solution:
    def maxTargetNodes(self, edges1, edges2, k):
        def counts(edges,radius):
            graph = [[] for _ in range(len(edges)+1)]
            for a,b in edges:
                graph[a].append(b)
                graph[b].append(a)
            result = []
            for root in range(len(graph)):
                stack = [(root,-1,radius)]
                total = 0
                while stack:
                    u,p,d = stack.pop()
                    total += 1
                    if d:
                        for v in graph[u]:
                            if v!=p:
                                stack.append((v,u,d-1))
                result.append(total)
            return result
        bonus = max(counts(edges2,k-1)) if k else 0
        return [v+bonus for v in counts(edges1,k)]
