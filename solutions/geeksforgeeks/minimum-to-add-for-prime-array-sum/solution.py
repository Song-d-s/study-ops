class Solution:
    def minNumber(self, arr):
        from math import isqrt
        s = sum(arr)
        if s<=2: return 2-s
        x = s|1
        while any(x%d==0 for d in range(3,isqrt(x)+1,2)): x+=2
        return x-s
