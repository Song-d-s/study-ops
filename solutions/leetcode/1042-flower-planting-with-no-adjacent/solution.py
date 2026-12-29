class Solution:
    def gardenNoAdj(self,n,paths):
        adj=[[] for _ in range(n)]
        for a,b in paths:
            adj[a-1].append(b-1)
            adj[b-1].append(a-1)
        colors=[0]*n
        for i in range(n):
            colors[i]=min({1,2,3,4}-{colors[j] for j in adj[i]})
        return colors
