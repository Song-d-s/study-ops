class Solution:
    def mincostTickets(self,days,costs):
        travel=set(days)
        dp=[0]
        for i in range(1,days[-1]+1):
            if i not in travel: dp.append(dp[-1])
            else:
                dp.append(min(dp[max(0,i-d)]+c for d,c in zip((1,7,30),costs)))
        return dp[-1]
