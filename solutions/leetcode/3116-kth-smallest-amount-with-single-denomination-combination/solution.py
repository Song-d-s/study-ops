class Solution:
    def findKthSmallest(self, coins, k):
        from math import lcm
        from collections import Counter
        terms = Counter({1:-1})
        for x in coins:
            for v,c in list(terms.items()):
                terms[lcm(x,v)] -= c
        terms[1] += 1
        lo,hi = 1,min(coins)*k
        while lo<hi:
            mid = (lo+hi)//2
            if sum(mid//v*c for v,c in terms.items())>=k:
                hi = mid
            else:
                lo = mid+1
        return lo
