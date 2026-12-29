class Solution:
    def closestDivisors(self,num):
        from math import isqrt
        for i in range(isqrt(num+2),0,-1):
            for x in (num+1,num+2):
                if x%i==0: return [i,x//i]
