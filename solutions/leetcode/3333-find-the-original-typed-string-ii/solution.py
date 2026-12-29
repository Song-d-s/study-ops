class Solution:
    def possibleStringCount(self, word, k):
        from itertools import groupby
        sizes = [len(list(g)) for _,g in groupby(word)]
        mod = 1000000007
        ans = 1
        for v in sizes:
            ans = ans*v%mod
        if len(sizes)>=k:
            return ans
        k -= len(sizes)
        dp = [1]+[0]*(k-1)
        for x in sizes:
            if x==1:
                continue
            nxt = []
            total = 0
            for i,v in enumerate(dp):
                total += v
                if i>=x:
                    total -= dp[i-x]
                nxt.append(total%mod)
            dp = nxt
        return (ans-sum(dp))%mod
