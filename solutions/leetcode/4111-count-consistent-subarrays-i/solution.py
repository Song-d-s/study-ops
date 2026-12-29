class Solution:
    def countConsistent(self, nums: list[int]) -> int:
        count = 0
        for left, x in enumerate(nums):
            mask = smallest = x
            for right in range(left, len(nums)):
                mask &= nums[right]
                smallest = min(smallest, nums[right])
                count += mask == smallest
        return count
