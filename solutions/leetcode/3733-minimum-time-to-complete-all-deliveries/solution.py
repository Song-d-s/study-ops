class Solution:
    def minimumTime(self, d, r):
        from math import lcm
        both = lcm(*r)
        lo,hi = 0,2*sum(d)
        while lo+1<hi:
            t = (lo+hi)//2
            if t-t//both>=sum(d) and all(t-t//x>=y for x,y in zip(r,d)):
                hi = t
            else:
                lo = t
        return hi
