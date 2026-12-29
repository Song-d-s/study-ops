class Solution:
    def valueAfterKSeconds(self, n, k):
        from math import comb
        return comb(n+k-1,k)%1000000007
