class Solution:
    def minCost(self, costs):
        if len(costs[0])==1: return costs[0][0] if len(costs)==1 else -1
        dp = costs[0]
        for row in costs[1:]:
            a = min(dp)
            i = dp.index(a)
            b = min(dp[:i]+dp[i+1:])
            dp = [x+(b if j==i else a) for j,x in enumerate(row)]
        return min(dp)
