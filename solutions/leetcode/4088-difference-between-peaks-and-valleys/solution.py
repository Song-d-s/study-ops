class Solution:
    def peakValleyDifference(self, nums: list[int]) -> int:
        difference = 0
        for i in range(1, len(nums) - 1):
            left, x, right = nums[i - 1], nums[i], nums[i + 1]
            if left < x > right:
                difference += x
            elif left > x < right:
                difference -= x
        return difference
