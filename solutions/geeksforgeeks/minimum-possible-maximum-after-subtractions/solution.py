class Solution:
    def minimumNumber(self, arr):
        from math import gcd
        from functools import reduce
        return reduce(gcd,arr)
