class Solution:
    def minimumSwaps(self, nums: list[int]) -> int:
        # Each misplaced zero in the nonzero prefix needs exactly one swap.
        boundary = len(nums) - nums.count(0)
        return sum(nums[i] == 0 for i in range(boundary))
