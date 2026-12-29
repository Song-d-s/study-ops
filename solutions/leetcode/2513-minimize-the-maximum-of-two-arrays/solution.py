class Solution:
    def minimizeSet(self, divisor1, divisor2, uniqueCnt1, uniqueCnt2):
        from math import lcm
        both = lcm(divisor1,divisor2)
        total = uniqueCnt1+uniqueCnt2
        lo,hi = total,2*total
        while lo<hi:
            m = (lo+hi)//2
            if m-m//divisor1>=uniqueCnt1 and m-m//divisor2>=uniqueCnt2 and m-m//both>=total:
                hi = m
            else:
                lo = m+1
        return lo
