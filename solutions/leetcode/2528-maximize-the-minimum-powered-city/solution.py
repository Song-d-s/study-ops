class Solution:
    def maxPower(self, stations, r, k):
        from itertools import accumulate
        n = len(stations)
        p = list(accumulate(stations,initial=0))
        power = [p[min(n,i+r+1)]-p[max(0,i-r)] for i in range(n)]
        def ok(x):
            end = [0]*n
            extra = used = 0
            for i,v in enumerate(power):
                extra -= end[i]
                d = x-v-extra
                if d>0:
                    used += d
                    if used>k:
                        return False
                    extra += d
                    j = i+2*r+1
                    if j<n:
                        end[j] += d
            return True
        lo = min(power)
        hi = lo+k
        while lo<hi:
            mid = (lo+hi+1)//2
            if ok(mid):
                lo = mid
            else:
                hi = mid-1
        return lo
