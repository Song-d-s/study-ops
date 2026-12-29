class Solution:
    def maxScore(self, nums):
        from math import gcd,lcm
        def score(a):
            return gcd(*a)*lcm(*a)
        return max([score(nums)]+[score(nums[:i]+nums[i+1:]) for i in range(len(nums))])
