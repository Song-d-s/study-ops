class Solution:
    def findWays(self, n):
        from math import comb
        return 0 if n%2 else comb(n,n//2)//(n//2+1)
