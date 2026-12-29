class Solution:
    def minSessions(self, tasks, sessionTime):
        n = len(tasks)
        dp = [(n+1,0)]*(1<<n)
        dp[0] = (1,0)
        for mask in range(1<<n):
            count,used = dp[mask]
            for i,t in enumerate(tasks):
                bit = 1<<i
                if not mask & bit:
                    candidate = (count,used+t) if used+t<=sessionTime else (count+1,t)
                    dp[mask|bit] = min(dp[mask|bit],candidate)
        return dp[-1][0]
