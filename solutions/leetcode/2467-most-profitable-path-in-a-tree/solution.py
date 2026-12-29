class Solution:
    def mostProfitablePath(self, edges, bob, amount):
        n = len(amount)
        graph = [[] for _ in amount]
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        parent = [-1]*n
        depth = [0]*n
        order = [0]
        for u in order:
            for v in graph[u]:
                if v!=parent[u]:
                    parent[v] = u
                    depth[v] = depth[u]+1
                    order.append(v)
        time = 0
        while bob!=-1:
            if time<depth[bob]:
                amount[bob] = 0
            elif time==depth[bob]:
                amount[bob] //= 2
            time += 1
            bob = parent[bob]
        for u in reversed(order):
            amount[u] += max((amount[v] for v in graph[u] if v!=parent[u]),default=0)
        return amount[0]
