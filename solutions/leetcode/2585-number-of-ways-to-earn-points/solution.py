class Solution:
    def waysToReachTarget(self, target, types):
        dp = [1]+[0]*target
        for count,v in types:
            nxt = dp[:]
            for i in range(v,target+1):
                nxt[i] += nxt[i-v]
                j = i-(count+1)*v
                if j>=0:
                    nxt[i] -= dp[j]
                nxt[i] %= 1000000007
            dp = nxt
        return dp[-1]
