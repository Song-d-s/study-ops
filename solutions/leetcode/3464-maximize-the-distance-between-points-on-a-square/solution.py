class Solution:
    def maxDistance(self, side, points, k):
        from bisect import bisect_left
        def position(x,y):
            if y==0:
                return x
            if x==side:
                return side+y
            if y==side:
                return 3*side-x
            return 4*side-y
        a = sorted(position(x,y) for x,y in points)
        n = len(a)
        def ok(d):
            nxt = [bisect_left(a,v+d) for v in a]+[n]
            for i,v in enumerate(a):
                j = i
                for _ in range(k-1):
                    j = nxt[j]
                if j==n:
                    break
                if a[j]-v<=4*side-d:
                    return True
            return False
        lo,hi = 0,side
        while lo<hi:
            mid = (lo+hi+1)//2
            if ok(mid):
                lo = mid
            else:
                hi = mid-1
        return lo
