class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        from math import fsum

        def ratios():
            for left, x in enumerate(nums):
                low = high = x
                for right in range(left, len(nums)):
                    low = min(low, nums[right])
                    high = max(high, nums[right])
                    yield high / low

        return fsum(ratios())
