class Solution:
    def minOperations(self, nums, numsDivide):
        from math import gcd
        d = gcd(*numsDivide)
        for i,x in enumerate(sorted(nums)):
            if d%x==0:
                return i
        return -1
