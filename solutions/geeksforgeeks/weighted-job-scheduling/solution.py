class Solution:
    def maxProfit(self, jobs):
        from bisect import bisect_right
        ends=[]
        dp=[0]
        for s,e,w in sorted(jobs,key=lambda a:a[1]):
            dp.append(max(dp[-1],dp[bisect_right(ends,s)]+w))
            ends.append(e)
        return dp[-1]
