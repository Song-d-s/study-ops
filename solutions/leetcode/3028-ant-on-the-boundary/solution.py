class Solution:
    def returnToBoundaryCount(self, nums):
        from itertools import accumulate
        return sum(x == 0 for x in accumulate(nums))
