class Solution:
    def findMaxK(self, nums):
        values = set(nums)
        return max((x for x in values if -x in values), default=-1)
