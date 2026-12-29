class Solution:
    def paintWalls(self, cost, time):
        n = len(cost)
        dp = [0]+[float('inf')]*n
        for c,t in zip(cost,time):
            for i in range(n,0,-1):
                dp[i] = min(dp[i],c+dp[max(0,i-t-1)])
        return dp[n]
