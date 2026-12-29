class Solution:
    def minExtraChar(self, s, dictionary):
        words = set(dictionary)
        dp = [0]
        for end in range(1,len(s)+1):
            best = dp[-1]+1
            for i in range(end):
                if s[i:end] in words:
                    best = min(best,dp[i])
            dp.append(best)
        return dp[-1]
