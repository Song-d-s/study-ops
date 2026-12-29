class Solution:
    def maxProbability(self,n,edges,succProb,start_node,end_node):
        from heapq import heappop,heappush
        g=[[] for _ in range(n)]
        for (a,b),p in zip(edges,succProb):
            g[a].append((b,p))
            g[b].append((a,p))
        best=[0.0]*n
        best[start_node]=1
        h=[(-1,start_node)]
        while h:
            v,i=heappop(h)
            if i==end_node: return -v
            if -v<best[i]: continue
            for j,p in g[i]:
                x=-v*p
                if x>best[j]:
                    best[j]=x
                    heappush(h,(-x,j))
        return 0.0
