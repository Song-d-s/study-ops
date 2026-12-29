class Solution:
    def differenceOfSum(self, nums):
        return abs(sum(nums) - sum(int(c) for x in nums for c in str(x)))
