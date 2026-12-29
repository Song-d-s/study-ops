class Solution:
    def countPaths(self, n, edges):
        g=[[] for _ in range(n)]
        for x,y in edges:
            g[x].append(y)
            g[y].append(x)
        ans=[0]*n
        seen=[0]*(2*n+1)
        def dfs(x,parent,v):
            before=seen[v]
            w=v+(1 if x%2 else -1)
            seen[w]+=1
            for y in g[x]:
                if y!=parent: dfs(y,x,w)
            ans[x]=seen[v]-before
        dfs(0,-1,n)
        return ans
