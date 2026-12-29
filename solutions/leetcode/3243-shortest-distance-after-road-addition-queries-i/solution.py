class Solution:
    def shortestDistanceAfterQueries(self, n, queries):
        graph = [[] for _ in range(n)]
        ans = []
        for a,b in queries:
            graph[a].append(b)
            dp = list(range(n))
            for i in range(n-1):
                dp[i+1] = min(dp[i+1],dp[i]+1)
                for j in graph[i]:
                    dp[j] = min(dp[j],dp[i]+1)
            ans.append(dp[-1])
        return ans
