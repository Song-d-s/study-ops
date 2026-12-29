class Solution:
    def deleteString(self, s):
        n = len(s)
        if len(set(s))==1:
            return n
        dp = [1]*n
        for i in range(n-2,-1,-1):
            for j in range(i+1,(n+i)//2+1):
                if dp[j]>=dp[i] and s[i:j]==s[j:2*j-i]:
                    dp[i] = dp[j]+1
        return dp[0]
