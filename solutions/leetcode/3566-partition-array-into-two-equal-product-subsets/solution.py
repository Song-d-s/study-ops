class Solution:
    def checkEqualPartitions(self, nums, target):
        from math import prod
        if prod(nums)!=target**2:
            return False
        possible = {1}
        for x in nums:
            possible |= {v*x for v in possible if target%(v*x)==0}
        return target in possible
