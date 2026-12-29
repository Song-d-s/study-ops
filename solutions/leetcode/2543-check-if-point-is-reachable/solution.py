class Solution:
    def isReachable(self, targetX, targetY):
        from math import gcd
        d = gcd(targetX,targetY)
        return d&(d-1)==0
