class Solution:
    def distinctSequences(self, n):
        from math import gcd
        from collections import Counter
        dp = {(0,0):1}
        m = 1000000007
        for _ in range(n):
            nxt = Counter()
            for (a,b),v in dp.items():
                for c in range(1,7):
                    if c!=a and c!=b and (not b or gcd(b,c)==1):
                        nxt[b,c] = (nxt[b,c]+v)%m
            dp = nxt
        return sum(dp.values())%m
