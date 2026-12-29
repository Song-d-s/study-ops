class Solution:
    def maxAscendingSum(self, nums):
        best = current = nums[0]
        for prev, x in zip(nums, nums[1:]):
            current = current+x if prev < x else x
            best = max(best, current)
        return best
