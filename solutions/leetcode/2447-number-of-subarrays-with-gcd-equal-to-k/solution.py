class Solution:
    def subarrayGCD(self, nums, k):
        from math import gcd
        total = 0
        for i in range(len(nums)):
            g = 0
            for j in range(i,len(nums)):
                g = gcd(g,nums[j])
                if g%k:
                    break
                total += g==k
        return total
