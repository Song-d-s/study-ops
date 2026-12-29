class Solution:
    def minimumTotalPrice(self, n, edges, price, trips):
        adj = [[] for _ in price]
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        count = [0]*n
        def visit(i,p,t):
            if i==t or any(visit(j,i,t) for j in adj[i] if j!=p):
                count[i] += 1
                return True
            return False
        for a,b in trips:
            visit(a,-1,b)
        def cost(i,p):
            a = price[i]*count[i]
            b = a//2
            for j in adj[i]:
                if j!=p:
                    x,y = cost(j,i)
                    a += min(x,y)
                    b += x
            return a,b
        return min(cost(0,-1))
