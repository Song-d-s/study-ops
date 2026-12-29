class Solution:
    def minTime(self,n,edges,hasApple):
        graph=[[] for _ in range(n)]
        for a,b in edges:
            graph[a].append(b)
            graph[b].append(a)
        order=[0]
        parent=[-1]*n
        for i in order:
            for j in graph[i]:
                if j!=parent[i]:
                    parent[j]=i
                    order.append(j)
        cost=0
        for i in reversed(order[1:]):
            if hasApple[i]:
                cost+=2
                hasApple[parent[i]]=True
        return cost
