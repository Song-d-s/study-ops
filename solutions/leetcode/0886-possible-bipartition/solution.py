class Solution:
    def possibleBipartition(self,n,dislikes):
        adj=[[] for _ in range(n+1)]
        for x,y in dislikes:
            adj[x].append(y)
            adj[y].append(x)
        color=[0]*(n+1)
        for i in range(1,n+1):
            if color[i]: continue
            color[i]=1
            stack=[i]
            while stack:
                u=stack.pop()
                for v in adj[u]:
                    if color[v]==color[u]: return False
                    if not color[v]:
                        color[v]=-color[u]
                        stack.append(v)
        return True
