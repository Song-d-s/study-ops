class Solution:
    def numberOfWays(self, startPos, endPos, k):
        from math import comb
        d = abs(endPos-startPos)
        if d>k or (k-d)%2:
            return 0
        return comb(k,(k-d)//2)%1000000007
