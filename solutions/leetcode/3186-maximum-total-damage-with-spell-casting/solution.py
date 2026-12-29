class Solution:
    def maximumTotalDamage(self, power):
        from collections import Counter
        from bisect import bisect_left
        freq = Counter(power)
        values = sorted(freq)
        dp = [0]
        for x in values:
            dp.append(max(dp[-1],dp[bisect_left(values,x-2)]+x*freq[x]))
        return dp[-1]
