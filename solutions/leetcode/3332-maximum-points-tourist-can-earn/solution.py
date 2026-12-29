class Solution:
    def maxScore(self, n, k, stayScore, travelScore):
        dp = [0]*n
        for stay in reversed(stayScore):
            dp = [max(stay[i]+dp[i],max((v+dp[j] for j,v in enumerate(row) if i!=j),default=0)) for i,row in enumerate(travelScore)]
        return max(dp)
