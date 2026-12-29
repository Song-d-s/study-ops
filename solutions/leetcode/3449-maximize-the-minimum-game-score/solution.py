class Solution:
    def maxScore(self, points, m):
        def ok(x):
            used = carry = skip = 0
            for v in points:
                need = (x+v-1)//v
                if need>carry:
                    d = need-carry
                    used += 2*d-1+skip
                    if used>m:
                        return False
                    carry = d-1
                    skip = 0
                else:
                    carry = 0
                    skip += 1
            return True
        lo,hi = 0,min(points)*m
        while lo<hi:
            mid = (lo+hi+1)//2
            if ok(mid):
                lo = mid
            else:
                hi = mid-1
        return lo
