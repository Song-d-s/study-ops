class Solution:
    def eventualSafeNodes(self,graph):
        from collections import deque
        rev=[[] for _ in graph]
        degree=list(map(len,graph))
        for i,edges in enumerate(graph):
            for j in edges: rev[j].append(i)
        q=deque(i for i,d in enumerate(degree) if not d)
        while q:
            for j in rev[q.popleft()]:
                degree[j]-=1
                if not degree[j]: q.append(j)
        return [i for i,d in enumerate(degree) if not d]
