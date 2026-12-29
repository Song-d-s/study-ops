class Solution:
    def minOperations(self, s1, s2, x):
        p = [i for i,(a,b) in enumerate(zip(s1,s2)) if a!=b]
        if len(p)%2:
            return -1
        dp = [0,x]
        for a,b in zip(p,p[1:]):
            dp.append(min(dp[-1]+x,dp[-2]+2*(b-a)))
        return dp[len(p)]//2
