class Solution:
    def maxRunTime(self, n, batteries):
        lo,hi = 0,sum(batteries)//n
        while lo<hi:
            t = (lo+hi+1)//2
            if sum(min(x,t) for x in batteries)>=n*t:
                lo = t
            else:
                hi = t-1
        return lo
