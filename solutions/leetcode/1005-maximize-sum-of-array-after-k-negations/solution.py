class Solution:
    def largestSumAfterKNegations(self, nums, k):
        nums.sort()
        for i, x in enumerate(nums):
            if k == 0 or x >= 0:
                break
            nums[i] = -x
            k -= 1
        return sum(nums) - 2 * (k % 2) * min(nums)
