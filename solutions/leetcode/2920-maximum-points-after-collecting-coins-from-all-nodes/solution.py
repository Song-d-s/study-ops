class Solution:
    def maximumPoints(self, edges, coins, k):
        g = [[] for _ in coins]
        for a,b in edges:
            g[a].append(b)
            g[b].append(a)
        q = [(0,-1)]
        for i,p in q:
            for j in g[i]:
                if j!=p:
                    q.append((j,i))
        levels = max(coins).bit_length()
        dp = [[0]*(levels+1) for _ in coins]
        for i,p in reversed(q):
            for j in range(levels):
                v = coins[i]>>j
                dp[i][j] = max(v-k+dp[i][j],v//2+dp[i][j+1])
                if p>=0:
                    dp[p][j] += dp[i][j]
        return dp[0][0]
