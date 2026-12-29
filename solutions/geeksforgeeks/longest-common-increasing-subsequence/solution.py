class Solution:
    def LCIS(self, a, b):
        dp = [0]*len(b)
        for x in a:
            best = 0
            for j,y in enumerate(b):
                if y<x:
                    best = max(best,dp[j])
                elif y==x:
                    dp[j] = max(dp[j],best+1)
        return max(dp,default=0)
