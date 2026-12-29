class Solution:
    def repairCars(self, ranks, cars):
        from collections import Counter
        from math import isqrt
        freq = Counter(ranks)
        lo,hi = 1,min(ranks)*cars*cars
        while lo<hi:
            mid = (lo+hi)//2
            if sum(f*isqrt(mid//r) for r,f in freq.items())>=cars:
                hi = mid
            else:
                lo = mid+1
        return lo
