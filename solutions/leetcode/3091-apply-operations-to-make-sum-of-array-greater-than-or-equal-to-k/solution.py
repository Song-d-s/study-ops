class Solution:
    def minOperations(self, k):
        from math import isqrt
        return min(x-1+(k-1)//x for x in range(1,isqrt(k)+2))
