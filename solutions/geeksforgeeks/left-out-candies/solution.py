class Solution:
    def leftCandies(self, n, m):
        from math import isqrt
        m %= n*(n+1)//2
        i = (isqrt(8*m+1)-1)//2
        return m-i*(i+1)//2
