class Solution:
    def collectTheCoins(self, coins, edges):
        n = len(coins)
        adj = [set() for _ in coins]
        for a,b in edges:
            adj[a].add(b)
            adj[b].add(a)
        q = [i for i in range(n) if not coins[i] and len(adj[i])==1]
        for i in q:
            if adj[i]:
                j = adj[i].pop()
                adj[j].remove(i)
                if len(adj[j])==1 and not coins[j]:
                    q.append(j)
        for _ in range(2):
            leaves = [i for i in range(n) if len(adj[i])==1]
            for i in leaves:
                if adj[i]:
                    adj[adj[i].pop()].remove(i)
        return sum(map(len,adj))
